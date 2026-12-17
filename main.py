# Feedback Analyzer API
# aplikasi menerima masukan (feedback) pelanggan, meneruskannya ke LLM dari Groq,
# lalu mengembalikan hasil analisis dalam bentuk JSON.

import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from groq import AsyncGroq, AuthenticationError, RateLimitError
from pydantic import BaseModel, Field, ValidationError

# 1. baca file .env supaya API key tidak ditulis langsung di kode
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# client Groq hanya dibuat kalau API key sudah diisi
client = AsyncGroq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

app = FastAPI(
    title="Feedback Analyzer API",
    description="Menganalisis masukan pelanggan menjadi sentimen, ringkasan, poin positif, masalah, saran, dan tingkat prioritas.",
)


# 2. bentuk data yang masuk dan keluar (pydantic)
class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=5, max_length=5000, description="Masukan pelanggan yang mau dianalisis")
    prompt_version: str = Field(default="C", pattern="^[ABC]$", description="Versi prompt yang dipakai: A, B, atau C")


class FeedbackAnalysis(BaseModel):
    sentiment: str = Field(description="positive, negative, atau neutral")
    summary: str = Field(description="Ringkasan masukan pelanggan")
    positive_points: list[str] = Field(description="Hal yang dipuji pelanggan")
    problems: list[str] = Field(description="Masalah yang dikeluhkan pelanggan")
    suggestions: list[str] = Field(description="Saran perbaikan")
    priority: str = Field(description="high, medium, atau low")


class AnalyzeResponse(BaseModel):
    prompt_version: str
    model: str
    analysis: FeedbackAnalysis


# 3. tiga versi system prompt untuk eksperimen. masukan pelanggan dikirim terpisah sebagai pesan user
PROMPT_A = "Analisis masukan pelanggan berikut."

PROMPT_B = """Kamu adalah analis pengalaman pelanggan sebuah toko online.
Tugasmu menganalisis masukan pelanggan berikut dan menjelaskan isi serta perasaan pelanggannya.
Masukan ini dikirim pelanggan setelah memakai aplikasi toko online, jadi biasanya membahas pengiriman, harga, aplikasi, atau pelayanan."""

PROMPT_C = """ROLE: Kamu adalah analis pengalaman pelanggan sebuah toko online.

TASK: Analisis masukan pelanggan yang dikirim dan susun hasilnya sesuai format di bawah.

CONTEXT: Masukan ini dikirim pelanggan setelah memakai aplikasi toko online, jadi biasanya membahas pengiriman, harga, aplikasi, atau pelayanan.

CONSTRAINT:
- Jawab hanya berdasarkan isi masukan. Jangan mengarang pujian atau keluhan yang tidak tertulis.
- Perhatikan nada bicara pelanggan. Kalimat yang terlihat seperti pujian tetapi menyebutkan pengalaman buruk, misalnya memuji padahal pesanan baru tiba setelah seminggu, adalah sarkasme dan dihitung sebagai keluhan.
- Gunakan bahasa Indonesia.
- Ringkasan maksimal 2 kalimat.
- Setiap poin pada daftar maksimal 20 kata.
- sentiment hanya boleh berisi "positive", "negative", atau "neutral".
- priority hanya boleh berisi "high", "medium", atau "low".
- Jika tidak ada poin positif atau tidak ada masalah, gunakan daftar kosong [].

OUTPUT FORMAT: Keluarkan satu objek JSON saja tanpa teks tambahan, dengan field persis seperti ini:
{"sentiment": "...", "summary": "...", "positive_points": ["..."], "problems": ["..."], "suggestions": ["..."], "priority": "..."}"""

SYSTEM_PROMPTS = {"A": PROMPT_A, "B": PROMPT_B, "C": PROMPT_C}


# 4. endpoint
@app.get("/")
def home():
    return {"message": "Feedback Analyzer API is running"}


def bersihkan_json(teks: str) -> str:
    # model kadang membungkus JSON dengan ```json ... ```, jadi pembungkusnya dibuang
    teks = teks.strip()
    if teks.startswith("```"):
        teks = teks.strip("`")
        if teks.lower().startswith("json"):
            teks = teks[4:]
    return teks.strip()


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    if client is None:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY belum diisi. Salin .env.example menjadi .env, lalu isi API key Groq di file itu.",
        )

    try:
        response = await client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPTS[request.prompt_version]},
                {"role": "user", "content": request.text},
            ],
        )
    except AuthenticationError:
        raise HTTPException(status_code=502, detail="API key Groq tidak valid. Periksa GROQ_API_KEY di file .env.")
    except RateLimitError:
        raise HTTPException(status_code=429, detail="Batas pemakaian API Groq tercapai. Coba lagi beberapa saat lagi.")
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Permintaan ke Groq gagal: {e}")

    raw_output = response.choices[0].message.content or ""

    try:
        analysis = FeedbackAnalysis.model_validate_json(bersihkan_json(raw_output))
    except ValidationError:
        raise HTTPException(
            status_code=502,
            detail={
                "message": "Output model bukan JSON yang sesuai format. Coba lagi atau gunakan prompt_version C.",
                "raw_output": raw_output,
            },
        )

    return AnalyzeResponse(prompt_version=request.prompt_version, model=GROQ_MODEL, analysis=analysis)
