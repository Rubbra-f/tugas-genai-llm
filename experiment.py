# menjalankan eksperimen Prompt A, B, dan C dengan input yang sama lewat aplikasi (POST /analyze)
# hasil asli dari aplikasi disimpan ke file experiment_results.md

import argparse
import json
from datetime import datetime

from fastapi.testclient import TestClient

import main

CONTOH_INPUT = """Pengirimannya cepat, pesanan sampai dalam dua hari dan packingnya aman. Tapi aplikasinya sering keluar sendiri saat saya mau bayar, jadi saya harus mencoba tiga kali. Vouchernya juga tidak bisa dipakai padahal masih berlaku. CS-nya ramah dan cepat membalas di chat."""


def blok(teks, bahasa="text"):
    # menampilkan teks apa adanya di file markdown
    return f"```{bahasa}\n{teks}\n```"


def jalankan_eksperimen():
    parser = argparse.ArgumentParser(description="Eksperimen prompt Feedback Analyzer API")
    parser.add_argument("--text", help="masukan pelanggan sendiri")
    parser.add_argument("--input-file", help="file .txt yang berisi masukan pelanggan")
    parser.add_argument("--versions", default="A,B,C", help="versi prompt yang dijalankan, pisahkan dengan koma")
    args = parser.parse_args()

    if main.client is None:
        print("GROQ_API_KEY belum diisi. Salin .env.example menjadi .env, lalu isi API key Groq di file itu.")
        return

    if args.input_file:
        with open(args.input_file, encoding="utf-8") as fh:
            teks = fh.read().strip()
    else:
        teks = (args.text or CONTOH_INPUT).strip()

    versi = [v.strip().upper() for v in args.versions.split(",")]
    client = TestClient(main.app)

    hasil = []
    for v in versi:
        print(f"menjalankan Prompt {v} ...")
        response = client.post("/analyze", json={"text": teks, "prompt_version": v})
        print(f"  status {response.status_code}")
        hasil.append((v, response.status_code, response.json()))

    with open("experiment_results.md", "w", encoding="utf-8") as fh:
        fh.write("# Hasil Eksperimen Prompt\n\n")
        fh.write(f"- Model: {main.GROQ_MODEL}\n")
        fh.write(f"- Waktu: {datetime.now():%d-%m-%Y %H:%M}\n\n")
        fh.write("## Input yang Digunakan\n\n" + blok(teks) + "\n\n")
        for v, status, body in hasil:
            fh.write(f"## Prompt {v}\n\n" + blok(main.SYSTEM_PROMPTS[v]) + "\n\n")
            fh.write(f"### Actual Output {v}\n\nStatus: {status}\n\n")
            fh.write(blok(json.dumps(body, ensure_ascii=False, indent=2), "json") + "\n\n")
    print("hasil disimpan di experiment_results.md")


if __name__ == "__main__":
    jalankan_eksperimen()
