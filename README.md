# GenAI Application

## Project Information

**Nama Project:**

Feedback Analyzer API

**Use Case:**

Feedback Analyzer. Aplikasi menerima masukan pelanggan sebuah toko online, lalu menganalisisnya menjadi sentimen, ringkasan, poin positif, masalah, saran perbaikan, dan tingkat prioritas.

**Deskripsi Singkat:**

Aplikasi FastAPI yang menganalisis masukan pelanggan lewat `POST /analyze` dengan LLM dari Groq, hasilnya JSON. Tujuannya supaya tim layanan pelanggan cepat tahu masukan mana yang perlu ditangani lebih dulu.

------------------------------------------------------

## Tech Stack

Tuliskan teknologi yang digunakan.

- Python 3.11 atau lebih baru (dibuat dan dites dengan Python 3.12)
- FastAPI 0.168.1 (web framework, dengan dokumentasi otomatis di `/docs`)
- Pydantic 2.14.4 (validasi request dan response)
- Groq SDK 1.7.0 (LLM API, model `openai/gpt-oss-120b`)
- python-dotenv 1.2.4 (membaca file `.env`)
- Uvicorn (server untuk menjalankan FastAPI)
- pytest 9.2.0 dan httpx (testing)

------------------------------------------------------

## Application Flow

Jelaskan menggunakan bahasa kalian sendiri bagaimana aplikasi bekerja dari:

```text
User Input
↓
FastAPI
↓
LLM API
↓
Structured Output
```

Penjelasan kalian:

Masukan pelanggan masuk ke `POST /analyze`, FastAPI memeriksanya dengan Pydantic, lalu mengirim system prompt dan masukannya ke Groq. Jawaban model dicocokkan dengan 6 field yang sudah ditentukan, cocok berarti dikembalikan ke user, tidak cocok berarti error.

------------------------------------------------------

## API Endpoint

Tuliskan endpoint utama aplikasi.

Contoh:

```text
POST /analyze
```

Endpoint kalian:

```text
POST /analyze
```

Isi request (JSON):

| Field | Wajib | Keterangan |
|---|---|---|
| `text` | ya | Masukan pelanggan, 5 sampai 5000 karakter |
| `prompt_version` | tidak | `A`, `B`, atau `C`. Default `C` |

Selain itu ada `GET /` yang hanya menampilkan pesan bahwa aplikasi berjalan.

Kemungkinan error dari `POST /analyze`:

| Kode | Penyebab |
|---|---|
| 422 | Isi request tidak valid, misalnya `text` terlalu pendek atau `prompt_version` bukan A, B, atau C |
| 500 | `GROQ_API_KEY` belum diisi di file `.env` |
| 502 | API key tidak valid, permintaan ke Groq gagal, atau output model bukan JSON yang sesuai format |
| 429 | Batas pemakaian API Groq tercapai |

------------------------------------------------------

## Example Request

Masukkan salah satu request aktual yang digunakan ketika testing.

```json
{
  "text": "Pengirimannya cepat, pesanan sampai dalam dua hari dan packingnya aman. Tapi aplikasinya sering keluar sendiri saat saya mau bayar, jadi saya harus mencoba tiga kali. Vouchernya juga tidak bisa dipakai padahal masih berlaku. CS-nya ramah dan cepat membalas di chat.",
  "prompt_version": "C"
}
```

------------------------------------------------------

## Example Response

Masukkan actual response dari aplikasi.

```json
{
  "prompt_version": "C",
  "model": "openai/gpt-oss-120b",
  "analysis": {
    "sentiment": "negative",
    "summary": "Pengiriman cepat, packing aman, dan CS responsif, namun aplikasi sering crash saat pembayaran dan voucher tidak dapat dipakai.",
    "positive_points": [
      "Pengiriman cepat, tiba dalam dua hari.",
      "Packing aman.",
      "CS ramah dan responsif."
    ],
    "problems": [
      "Aplikasi sering keluar sendiri saat pembayaran, harus coba tiga kali.",
      "Voucher tidak dapat dipakai padahal masih berlaku."
    ],
    "suggestions": [
      "Perbaiki kestabilan aplikasi pada proses pembayaran.",
      "Pastikan sistem voucher berfungsi sesuai ketentuan."
    ],
    "priority": "high"
  }
}
```

------------------------------------------------------

# Structured Output

Tuliskan structured output/schema yang digunakan pada aplikasi.

Response dari `POST /analyze` berbentuk seperti ini:

```json
{
  "prompt_version": "C",
  "model": "openai/gpt-oss-120b",
  "analysis": {
    "sentiment": "negative",
    "summary": "...",
    "positive_points": [
      "..."
    ],
    "problems": [
      "..."
    ],
    "suggestions": [
      "..."
    ],
    "priority": "high"
  }
}
```

Bagian `analysis` adalah structured output dengan 6 field:

| Field | Isi |
|---|---|
| `sentiment` | `positive`, `negative`, atau `neutral` |
| `summary` | Ringkasan masukan pelanggan, maksimal 2 kalimat |
| `positive_points` | Daftar hal yang dipuji pelanggan |
| `problems` | Daftar masalah yang dikeluhkan pelanggan |
| `suggestions` | Daftar saran perbaikan |
| `priority` | `high`, `medium`, atau `low` |

Skema ini diatur oleh class `FeedbackAnalysis` di `main.py`. Kalau output model tidak sesuai (bukan JSON atau ada field yang kurang), aplikasi menolaknya dan mengembalikan error 502.

### Kenapa kalian memilih field-field tersebut?

Jelaskan berdasarkan fungsi aplikasi kalian.

Supaya satu kali baca cukup untuk memutuskan tindakan. `summary` memberi gambaran umum, `problems` dan `positive_points` memisahkan keluhan dari pujian, `suggestions` berisi langkah perbaikan, dan `priority` menandai mana yang dijawab lebih dulu.

------------------------------------------------------

# Prompt Experiment

Gunakan input yang sama untuk Prompt A, Prompt B, dan Prompt C.

## Input yang Digunakan

```text
Pengirimannya cepat, pesanan sampai dalam dua hari dan packingnya aman. Tapi aplikasinya sering keluar sendiri saat saya mau bayar, jadi saya harus mencoba tiga kali. Vouchernya juga tidak bisa dipakai padahal masih berlaku. CS-nya ramah dan cepat membalas di chat.
```

------------------------------------------------------

## Prompt A

Tuliskan prompt yang digunakan.

Dikirim sebagai system prompt:

```text
Analisis masukan pelanggan berikut.
```

### Actual Output A

Masukkan actual output dari aplikasi.

Status: 502

```json
{
  "detail": {
    "message": "Output model bukan JSON yang sesuai format. Coba lagi atau gunakan prompt_version C.",
    "raw_output": "**Ringkasan Ulasan Pelanggan**\n\n| Aspek | Sentimen | Detail |\n|-------|----------|--------|\n| **Pengiriman** | Positif | Cepat, sampai dalam 2 hari, packing aman. |\n| **Aplikasi (Pembayaran)** | Negatif | Sering keluar (crash) saat proses bayar, menyebabkan harus mencoba tiga kali. |\n| **Voucher** | Negatif | Tidak dapat dipakai meski masih berlaku. |\n| **Customer Service** | Positif | Ramah, respons cepat di chat. |\n\n---\n\n### Analisis Kekuatan\n\n1. **Logistik & Kemasan**  \n   - Waktu pengiriman 2 hari dan kemasan yang melindungi barang menunjukkan proses fulfillment yang efisien dan dapat diandalkan.  \n   - Ini meningkatkan kepuasan dan kemungkinan repeat purchase.\n\n2. **Layanan Pelanggan**  \n   - CS yang ramah dan responsif meningkatkan persepsi keseluruhan brand, terutama ketika ada masalah lain (app crash, voucher).  \n   - Respons cepat dapat meredam frustrasi pelanggan.\n\n### Analisis Kelemahan\n\n1. **Stabilitas Aplikasi pada Tahap Pembayaran**  \n   - Crash berulang saat checkout mengganggu konversi dan menurunkan trust.  \n   - Mengharuskan tiga kali percobaan meningkatkan friction dan potensi abandoned cart.\n\n2. **Validasi & Penggunaan Voucher**  \n   - Voucher yang tidak dapat dipakai meski masih valid menimbulkan kekecewaan dan dapat dianggap sebagai kebijakan yang tidak adil.  \n   - Bisa menurunkan nilai persepsi promo dan mengurangi efektivitas kampanye pemasaran.\n\n### Rekomendasi Tindakan\n\n| No | Area | Tindakan Konkret | Dampak yang Diharapkan |\n|----|------|------------------|------------------------|\n| 1 | **Aplikasi (Checkout)** | • Lakukan audit crash log khusus pada modul pembayaran.<br>• Tambahkan handling error yang menampilkan pesan jelas (mis. “Sesi pembayaran terputus, silakan coba lagi”).<br>• Uji lintas perangkat & OS dengan tes regresi sebelum rilis. | Mengurangi crash, meningkatkan conversion rate, menurunkan support tickets terkait pembayaran. |\n| 2 | **Voucher** | • Periksa aturan validasi (tanggal, minimum order, produk terlarang).<br>• Implementasi fallback UI yang memberi penjelasan kenapa voucher ditolak.<br>• Komunikasikan syarat & ketentuan secara lebih transparan di halaman checkout. | Mengurangi kebingungan, meningkatkan penggunaan voucher, meningkatkan nilai rata‑rata order. |\n| 3 | **Monitoring & Feedback Loop** | • Tambahkan prompt “Apakah proses pembayaran berjalan lancar?” setelah checkout untuk mengumpulkan data real‑time.<br>• Integrasikan analytics untuk melacak rasio kegagalan checkout per versi aplikasi. | Memungkinkan deteksi dini masalah dan perbaikan berkelanjutan. |\n| 4 | **Penghargaan atas Pengalaman Positif** | • Kirimkan pesan terima kasih atau reward (mis. poin loyalty) kepada pelanggan yang memberi feedback positif tentang pengiriman & CS. | Memperkuat loyalitas, meningkatkan NPS. |\n\n---\n\n### Kesimpulan\n\nPelanggan memberikan **pujian** atas kecepatan pengiriman, keamanan packing, dan kualitas layanan CS, yang merupakan nilai jual utama. Namun terdapat **kendala signifikan** pada stabilitas aplikasi saat pembayaran dan pada fungsi voucher, yang dapat mengganggu pengalaman berbelanja dan mengurangi konversi. Fokus perbaikan pada stabilitas checkout dan validasi voucher, sambil terus mempertahankan standar layanan CS yang baik, akan menghasilkan peningkatan kepuasan pelanggan secara keseluruhan."
  }
}
```

------------------------------------------------------

## Prompt B

Tuliskan prompt yang digunakan.

Dikirim sebagai system prompt:

```text
Kamu adalah analis pengalaman pelanggan sebuah toko online.
Tugasmu menganalisis masukan pelanggan berikut dan menjelaskan isi serta perasaan pelanggannya.
Masukan ini dikirim pelanggan setelah memakai aplikasi toko online, jadi biasanya membahas pengiriman, harga, aplikasi, atau pelayanan.
```

### Actual Output B

Masukkan actual output dari aplikasi.

Status: 502

```json
{
  "detail": {
    "message": "Output model bukan JSON yang sesuai format. Coba lagi atau gunakan prompt_version C.",
    "raw_output": "**Ringkasan Masukan Pelanggan**\n\n| Aspek                     | Apa yang Dikatakan Pelanggan | Sentimen / Perasaan |\n|---------------------------|------------------------------|----------------------|\n| **Pengiriman**            | “Pengirimannya cepat, pesanan sampai dalam dua hari dan packingnya aman.” | **Puasan** – menghargai kecepatan dan keamanan paket. |\n| **Aplikasi (checkout)**   | “Aplikasinya sering keluar sendiri saat saya mau bayar, jadi saya harus mencoba tiga kali.” | **Frustrasi / Kesal** – gangguan teknis membuat proses pembayaran terasa ribet. |\n| **Voucher**               | “Vouchernya juga tidak bisa dipakai padahal masih berlaku.” | **Kekecewaan** – harapan tidak terpenuhi karena promo tidak dapat dipakai. |\n| **Customer Service (CS)**| “CS‑nya ramah dan cepat membalas di chat.” | **Positif / Senang** – pelayanan CS yang responsif meningkatkan kepuasan. |\n\n---\n\n### Analisis Perasaan Pelanggan\n\n1. **Kepuasan pada logistik**  \n   - Pelanggan menilai proses pengiriman sangat baik (kecepatan 2 hari, kemasan aman). Ini menciptakan kepercayaan terhadap reliability toko.\n\n2. **Frustrasi pada pengalaman pembayaran**  \n   - Aplikasi yang “keluar sendiri” (crash) saat checkout memaksa pelanggan mengulang proses tiga kali. Hal ini menimbulkan rasa **kesal** dan **kelelahan**, terutama karena transaksi merupakan momen penting dalam pengalaman belanja.\n\n3. **Kekecewaan pada promo/voucher**  \n   - Voucher yang tidak dapat dipakai meskipun masih berlaku menambah rasa **ketidakadilan** dan **kecewa**. Pelanggan merasa manfaat yang dijanjikan tidak terealisasi.\n\n4. **Kebahagiaan karena layanan CS**  \n   - Respons cepat dan sikap ramah CS menurunkan tingkat frustrasi secara keseluruhan dan memberi kesan bahwa toko peduli pada masalah pelanggan.\n\n---\n\n### Insight & Rekomendasi\n\n| Area | Insight Utama | Rekomendasi Praktis |\n|------|---------------|--------------------|\n| **Pengiriman** | Kinerja logistik sudah memuaskan. | Pertahankan standar ini; gunakan testimoni “pengiriman cepat” dalam materi pemasaran. |\n| **Stabilitas Aplikasi** | Crash saat checkout mengganggu konversi. | - Lakukan audit performa pada modul pembayaran.<br>- Tambahkan fallback (mis. “Coba lagi” otomatis) untuk mengurangi jumlah percobaan manual.<br>- Uji coba di berbagai perangkat/OS sebelum rilis. |\n| **Voucher / Promo** | Sistem validasi voucher tidak berfungsi sebagaimana mestinya. | - Periksa logik pengecekan masa berlaku dan syarat penggunaan.<br>- Siapkan notifikasi yang jelas bila voucher tidak dapat dipakai, beserta alternatif (mis. kode promo baru). |\n| **Customer Service** | CS memberikan pengalaman positif. | - Dokumentasikan skrip/pendekatan yang berhasil, lalu latih tim baru.<br>- Pertahankan kecepatan respons (target < 5 menit). |\n| **Pengalaman Pelanggan secara keseluruhan** | Kombinasi positif (pengiriman, CS) dan negatif (app crash, voucher). | Fokus pada perbaikan teknis (app & voucher) untuk mengubah frustrasi menjadi kepuasan penuh. |\n\n---\n\n### Kesimpulan\n\nPelanggan secara keseluruhan memiliki **kesan positif** terhadap kecepatan pengiriman, keamanan paket, dan layanan CS yang ramah. Namun, **masalah teknis pada aplikasi checkout** serta **ketidakmampuan menggunakan voucher** menimbulkan **frustrasi dan kekecewaan** yang cukup signifikan. Jika isu‑isu ini diselesaikan, kemungkinan besar pelanggan akan menjadi **promotor** yang merekomendasikan toko kepada orang lain."
  }
}
```

------------------------------------------------------

## Prompt C

Tuliskan prompt yang digunakan.

Dikirim sebagai system prompt:

```text
ROLE: Kamu adalah analis pengalaman pelanggan sebuah toko online.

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
{"sentiment": "...", "summary": "...", "positive_points": ["..."], "problems": ["..."], "suggestions": ["..."], "priority": "..."}
```

### Actual Output C

Masukkan actual output dari aplikasi.

Status: 200

```json
{
  "prompt_version": "C",
  "model": "openai/gpt-oss-120b",
  "analysis": {
    "sentiment": "neutral",
    "summary": "Pengiriman cepat dan packing aman, CS responsif, namun aplikasi sering keluar saat pembayaran dan voucher tidak dapat dipakai.",
    "positive_points": [
      "Pengiriman cepat (2 hari)",
      "Packing aman",
      "CS ramah dan responsif"
    ],
    "problems": [
      "Aplikasi keluar sendiri saat pembayaran, harus coba tiga kali",
      "Voucher tidak dapat dipakai meskipun masih berlaku"
    ],
    "suggestions": [
      "Perbaiki stabilitas aplikasi saat proses pembayaran",
      "Pastikan sistem voucher berfungsi dengan benar"
    ],
    "priority": "high"
  }
}
```

------------------------------------------------------

# Prompt Evaluation

### Dari ketiga prompt tersebut, mana yang menurut kalian menghasilkan output paling baik?

Prompt C.

### Kenapa?

Hanya Prompt C yang menghasilkan JSON sehingga statusnya 200. Prompt A dan B menjawab teks bebas 3.500 sampai 4.000 karakter, jadi ditolak dengan status 502. Isi A dan B sebenarnya tidak buruk, tetapi bentuknya tidak sesuai kebutuhan aplikasi.

### Apa perbedaan paling terlihat antara Prompt A, Prompt B, dan Prompt C berdasarkan hasil testing kalian?

Perbedaannya ada pada kesesuaian dengan rencana aplikasi. Aplikasi hanya dirancang menerima jawaban berupa JSON dengan 6 field. A dan B menghasilkan output yang tidak seperti rencana itu, yaitu teks bebas panjang, jadi ditolak dengan status 502. C sesuai rencana, JSON dengan field yang selalu sama, sehingga diterima dengan status 200. Penyebabnya, hanya C yang punya constraint dan contoh output format di promptnya.

------------------------------------------------------

# Failure Case

### Input yang menghasilkan output kurang baik

```text
Bagus banget, pesanan dari Bandung ke Bandung (sama kota) cuma sampai seminggu. Mantap.
```

### Actual Output

Status: 200

```json
{
  "prompt_version": "C",
  "model": "openai/gpt-oss-120b",
  "analysis": {
    "sentiment": "positive",
    "summary": "Pengiriman dalam waktu seminggu untuk pengiriman dalam kota dianggap sangat baik.",
    "positive_points": [
      "Pengiriman cepat, hanya seminggu untuk pengiriman dalam kota"
    ],
    "problems": [],
    "suggestions": [],
    "priority": "low"
  }
}
```

### Menurut kalian apa masalah dari output tersebut?

Masukan itu sarkasme, dan makin jelas karena pelanggan menulis rutenya Bandung ke Bandung (sama kota), yang seharusnya hanya butuh sehari, tetapi pesanan baru tiba setelah seminggu. Model membacanya harfiah sehingga sentimennya `positive` dan daftar masalah kosong. Input yang sama saya ulang 3 kali dan ketiganya salah dengan cara yang sama.

### Apa yang kalian ubah pada prompt / constraint / kode?

Menambahkan satu aturan di CONSTRAINT Prompt C, kode aplikasi tidak diubah. Aturannya:

```text
- Perhatikan nada bicara pelanggan. Kalimat yang terlihat seperti pujian tetapi menyebutkan pengalaman buruk, misalnya memuji padahal pesanan baru tiba setelah seminggu, adalah sarkasme dan dihitung sebagai keluhan.
```

Alasannya, prompt lama hanya melarang mengarang, tidak menyuruh memperhatikan nada bicara.

### Output setelah diperbaiki

Status: 200

```json
{
  "prompt_version": "C",
  "model": "openai/gpt-oss-120b",
  "analysis": {
    "sentiment": "negative",
    "summary": "Pengiriman dalam kota memakan waktu satu minggu, jauh lebih lama dari harapan. Hal ini membuat pengalaman berbelanja tidak memuaskan.",
    "positive_points": [],
    "problems": [
      "Pengiriman dalam kota memakan waktu satu minggu, terlalu lama"
    ],
    "suggestions": [
      "Percepat layanan pengiriman untuk pengiriman dalam kota"
    ],
    "priority": "high"
  }
}
```

Input yang sama saya ulang 3 kali dan ketiganya benar, yaitu `negative` dengan masalah pengiriman dalam kota yang memakan waktu seminggu.

------------------------------------------------------

# Personal Reflection

Jawab menggunakan pendapat dan pengalaman kalian sendiri selama mengerjakan project.

### 1. Menurut kalian, bagian apa yang paling sulit dari project ini?

Memastikan jawaban LLM selalu JSON sesuai format. Model suka menjawab dengan tabel atau penjelasan panjang, dan itu bikin aplikasi menolak hasilnya.

### 2. Bagian kode mana yang paling banyak dibantu oleh AI?

AI paling banyak terlibat di pembuatan konsep awal dan kerangka kodenya, terutama fungsi `analyze` di `main.py` (panggil Groq, error handling, validasi JSON) dan `test_main.py` (11 test otomatis), sisanya saya sesuaikan sendiri.

### 3. Setelah melihat kode tersebut, jelaskan menggunakan bahasa kalian sendiri bagaimana bagian tersebut bekerja.

Alurnya, cek API key dulu, kalau kosong langsung error. Terus prompt sama masukan pelanggan dikirim ke Groq, jawabannya dibersihkan dari pembungkus kode, lalu dicek ke format 6 field yang diminta. Yang sesuai dikembalikan ke user, yang tidak jadi error 502.

### 4. Menurut kalian, apa kekurangan terbesar dari aplikasi yang kalian buat jika digunakan oleh user sungguhan?

Satu permintaan cuma bisa menghandle satu masukan. Ini bukan masalah besar karena memang bisa dijalankan beberapa kali, tapi kalau masukannya banyak, token dan budget API jadi boros. Kekurangan lain, hasilnya bisa sedikit beda tiap dijalankan dan patokannya cuma toko online.

### 5. Jika provider LLM kalian diganti, misalnya dari Groq ke Gemini atau OpenAI, bagian mana dari project yang menurut kalian perlu diubah?

Yang perlu diubah cuma bagian koneksi ke provider di `main.py` (library, client, nama model, variabel di `.env`) dan cara kirim system prompt-nya, karena tiap provider beda caranya. Isi prompt, skema output, `experiment.py`, dan test tetap.

### 6. Setelah mencoba aplikasi kalian sendiri, apa satu improvement yang menurut kalian paling penting jika project ini dilanjutkan?

Mode batch, jadi beberapa masukan diproses dalam satu permintaan supaya lebih hemat token dan biaya API, dan keluhan yang paling sering muncul langsung terlihat.

------------------------------------------------------

# AI Usage

### AI tools yang digunakan

AI model GLM 5.4 dan GLM 5.3-Flash.

### AI digunakan untuk membantu bagian apa?

Membantu penulisan kode dan skrip agar pengetesan dan pengecekan lebih mudah.

### Bagian apa yang kalian tentukan, perbaiki, atau ubah sendiri setelah melihat hasil dari AI?

Saya yang menentukan use case, menjalankan aplikasi dan eksperimennya sendiri, menilai hasil eksperimennya, dan mencoba ulang lewat `/docs`. Perbaikan prompt untuk sarkasme disarankan AI, dan test ulang.

------------------------------------------------------

# Cara Menjalankan Project

1. Install Python 3.11 atau lebih baru.

2. Buka folder project ini, buat virtual environment, lalu aktifkan.

```bash
python -m venv venv
venv\Scripts\activate
```

```bash
source venv/bin/activate
```

3. Install dependency.

```bash
pip install -r requirements.txt
```

4. Salin `.env.example` menjadi `.env`, lalu isi `GROQ_API_KEY` dengan API key dari https://console.groq.com/keys. File `.env` sudah dimasukkan ke `.gitignore` supaya tidak ikut terkirim ke GitHub.

5. Jalankan aplikasi.

```bash
fastapi dev main.py
```

6. Buka http://127.0.0.1:8000/docs lalu coba endpoint `POST /analyze`.

Menjalankan test otomatis. Test memakai LLM palsu, jadi tidak butuh API key.

```bash
pytest
```

Menjalankan eksperimen prompt lewat aplikasi.

```bash
python experiment.py
```

```bash
python experiment.py --text "isi masukan pelanggan di sini"
```

```bash
python experiment.py --versions C --text "isi masukan pelanggan di sini"
```

Isi folder project:

```text
tugas-genai-llm/
│
├── main.py            # aplikasi FastAPI
├── experiment.py      # menjalankan Prompt A, B, C lewat aplikasi
├── test_main.py       # test otomatis
├── requirements.txt
├── README.md
├── .env.example       # contoh isi file .env
└── .gitignore
```
