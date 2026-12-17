# test otomatis untuk Feedback Analyzer API
# LLM-nya diganti dengan LLM palsu, jadi test bisa dijalankan tanpa API key dan tanpa internet
import json

import httpx
from fastapi.testclient import TestClient

import main

VALID_OUTPUT = json.dumps({
    "sentiment": "neutral",
    "summary": "Pelanggan puas dengan pengiriman tapi kecewa dengan aplikasi.",
    "positive_points": ["Pengiriman cepat"],
    "problems": ["Aplikasi sering keluar sendiri"],
    "suggestions": ["Perbaiki kestabilan aplikasi"],
    "priority": "high",
})

MASUKAN = {"text": "Pengirimannya cepat, tapi aplikasinya sering error saat bayar."}


class FakeLLM:
    """pengganti client Groq yang selalu mengembalikan teks yang sudah ditentukan"""

    def __init__(self, content, error=None):
        self.content = content
        self.error = error
        self.chat = self          # supaya client.chat.completions.create bisa dipanggil seperti pada client asli
        self.completions = self

    async def create(self, model, messages):
        if self.error:
            raise self.error
        message = type("Message", (), {"content": self.content})
        choice = type("Choice", (), {"message": message})
        return type("Response", (), {"choices": [choice]})()


def panggil(payload):
    return TestClient(main.app).post("/analyze", json=payload)


def error_groq(jenis, status_code):
    request = httpx.Request("POST", "https://api.groq.com/openai/v1/chat/completions")
    return jenis("error dari groq", response=httpx.Response(status_code, request=request), body=None)


def test_home():
    response = TestClient(main.app).get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Feedback Analyzer API is running"}


def test_analyze_berhasil(monkeypatch):
    monkeypatch.setattr(main, "client", FakeLLM(VALID_OUTPUT))
    response = panggil(MASUKAN)
    assert response.status_code == 200
    body = response.json()
    assert body["prompt_version"] == "C"
    assert body["analysis"]["sentiment"] == "neutral"
    assert len(body["analysis"]) == 6


def test_analyze_dengan_pembungkus_kode(monkeypatch):
    monkeypatch.setattr(main, "client", FakeLLM("```json\n" + VALID_OUTPUT + "\n```"))
    assert panggil(MASUKAN).status_code == 200


def test_analyze_output_bukan_json(monkeypatch):
    monkeypatch.setattr(main, "client", FakeLLM("Maaf, saya belum bisa menganalisis masukan itu."))
    response = panggil(MASUKAN)
    assert response.status_code == 502
    assert "raw_output" in response.json()["detail"]


def test_analyze_field_kurang(monkeypatch):
    output = json.loads(VALID_OUTPUT)
    del output["priority"]
    monkeypatch.setattr(main, "client", FakeLLM(json.dumps(output)))
    assert panggil(MASUKAN).status_code == 502


def test_analyze_api_key_belum_diisi(monkeypatch):
    monkeypatch.setattr(main, "client", None)
    response = panggil(MASUKAN)
    assert response.status_code == 500
    assert "GROQ_API_KEY" in response.json()["detail"]


def test_analyze_api_key_tidak_valid(monkeypatch):
    monkeypatch.setattr(main, "client", FakeLLM("", error=error_groq(main.AuthenticationError, 401)))
    response = panggil(MASUKAN)
    assert response.status_code == 502
    assert "tidak valid" in response.json()["detail"]


def test_analyze_batas_pemakaian(monkeypatch):
    monkeypatch.setattr(main, "client", FakeLLM("", error=error_groq(main.RateLimitError, 429)))
    assert panggil(MASUKAN).status_code == 429


def test_analyze_groq_error_lain(monkeypatch):
    monkeypatch.setattr(main, "client", FakeLLM("", error=RuntimeError("koneksi putus")))
    assert panggil(MASUKAN).status_code == 502


def test_analyze_versi_prompt_salah():
    assert panggil({"text": MASUKAN["text"], "prompt_version": "D"}).status_code == 422


def test_analyze_teks_terlalu_pendek():
    assert panggil({"text": "ok"}).status_code == 422
