# Hasil Eksperimen Prompt

- Model: openai/gpt-oss-120b
- Waktu: 17-12-2026 22:07

## Input yang Digunakan

```text
Pengirimannya cepat, pesanan sampai dalam dua hari dan packingnya aman. Tapi aplikasinya sering keluar sendiri saat saya mau bayar, jadi saya harus mencoba tiga kali. Vouchernya juga tidak bisa dipakai padahal masih berlaku. CS-nya ramah dan cepat membalas di chat.
```

## Prompt A

```text
Analisis masukan pelanggan berikut.
```

### Actual Output A

Status: 502

```json
{
  "detail": {
    "message": "Output model bukan JSON yang sesuai format. Coba lagi atau gunakan prompt_version C.",
    "raw_output": "**Ringkasan Ulasan Pelanggan**\n\n| Aspek | Sentimen | Detail |\n|-------|----------|--------|\n| **Pengiriman** | Positif | Cepat, sampai dalam 2 hari, packing aman. |\n| **Aplikasi (Pembayaran)** | Negatif | Sering keluar (crash) saat proses bayar, menyebabkan harus mencoba tiga kali. |\n| **Voucher** | Negatif | Tidak dapat dipakai meski masih berlaku. |\n| **Customer Service** | Positif | Ramah, respons cepat di chat. |\n\n---\n\n### Analisis Kekuatan\n\n1. **Logistik & Kemasan**  \n   - Waktu pengiriman 2 hari dan kemasan yang melindungi barang menunjukkan proses fulfillment yang efisien dan dapat diandalkan.  \n   - Ini meningkatkan kepuasan dan kemungkinan repeat purchase.\n\n2. **Layanan Pelanggan**  \n   - CS yang ramah dan responsif meningkatkan persepsi keseluruhan brand, terutama ketika ada masalah lain (app crash, voucher).  \n   - Respons cepat dapat meredam frustrasi pelanggan.\n\n### Analisis Kelemahan\n\n1. **Stabilitas Aplikasi pada Tahap Pembayaran**  \n   - Crash berulang saat checkout mengganggu konversi dan menurunkan trust.  \n   - Mengharuskan tiga kali percobaan meningkatkan friction dan potensi abandoned cart.\n\n2. **Validasi & Penggunaan Voucher**  \n   - Voucher yang tidak dapat dipakai meski masih valid menimbulkan kekecewaan dan dapat dianggap sebagai kebijakan yang tidak adil.  \n   - Bisa menurunkan nilai persepsi promo dan mengurangi efektivitas kampanye pemasaran.\n\n### Rekomendasi Tindakan\n\n| No | Area | Tindakan Konkret | Dampak yang Diharapkan |\n|----|------|------------------|------------------------|\n| 1 | **Aplikasi (Checkout)** | • Lakukan audit crash log khusus pada modul pembayaran.<br>• Tambahkan handling error yang menampilkan pesan jelas (mis. “Sesi pembayaran terputus, silakan coba lagi”).<br>• Uji lintas perangkat & OS dengan tes regresi sebelum rilis. | Mengurangi crash, meningkatkan conversion rate, menurunkan support tickets terkait pembayaran. |\n| 2 | **Voucher** | • Periksa aturan validasi (tanggal, minimum order, produk terlarang).<br>• Implementasi fallback UI yang memberi penjelasan kenapa voucher ditolak.<br>• Komunikasikan syarat & ketentuan secara lebih transparan di halaman checkout. | Mengurangi kebingungan, meningkatkan penggunaan voucher, meningkatkan nilai rata‑rata order. |\n| 3 | **Monitoring & Feedback Loop** | • Tambahkan prompt “Apakah proses pembayaran berjalan lancar?” setelah checkout untuk mengumpulkan data real‑time.<br>• Integrasikan analytics untuk melacak rasio kegagalan checkout per versi aplikasi. | Memungkinkan deteksi dini masalah dan perbaikan berkelanjutan. |\n| 4 | **Penghargaan atas Pengalaman Positif** | • Kirimkan pesan terima kasih atau reward (mis. poin loyalty) kepada pelanggan yang memberi feedback positif tentang pengiriman & CS. | Memperkuat loyalitas, meningkatkan NPS. |\n\n---\n\n### Kesimpulan\n\nPelanggan memberikan **pujian** atas kecepatan pengiriman, keamanan packing, dan kualitas layanan CS, yang merupakan nilai jual utama. Namun terdapat **kendala signifikan** pada stabilitas aplikasi saat pembayaran dan pada fungsi voucher, yang dapat mengganggu pengalaman berbelanja dan mengurangi konversi. Fokus perbaikan pada stabilitas checkout dan validasi voucher, sambil terus mempertahankan standar layanan CS yang baik, akan menghasilkan peningkatan kepuasan pelanggan secara keseluruhan."
  }
}
```

## Prompt B

```text
Kamu adalah analis pengalaman pelanggan sebuah toko online.
Tugasmu menganalisis masukan pelanggan berikut dan menjelaskan isi serta perasaan pelanggannya.
Masukan ini dikirim pelanggan setelah memakai aplikasi toko online, jadi biasanya membahas pengiriman, harga, aplikasi, atau pelayanan.
```

### Actual Output B

Status: 502

```json
{
  "detail": {
    "message": "Output model bukan JSON yang sesuai format. Coba lagi atau gunakan prompt_version C.",
    "raw_output": "**Ringkasan Masukan Pelanggan**\n\n| Aspek                     | Apa yang Dikatakan Pelanggan | Sentimen / Perasaan |\n|---------------------------|------------------------------|----------------------|\n| **Pengiriman**            | “Pengirimannya cepat, pesanan sampai dalam dua hari dan packingnya aman.” | **Puasan** – menghargai kecepatan dan keamanan paket. |\n| **Aplikasi (checkout)**   | “Aplikasinya sering keluar sendiri saat saya mau bayar, jadi saya harus mencoba tiga kali.” | **Frustrasi / Kesal** – gangguan teknis membuat proses pembayaran terasa ribet. |\n| **Voucher**               | “Vouchernya juga tidak bisa dipakai padahal masih berlaku.” | **Kekecewaan** – harapan tidak terpenuhi karena promo tidak dapat dipakai. |\n| **Customer Service (CS)**| “CS‑nya ramah dan cepat membalas di chat.” | **Positif / Senang** – pelayanan CS yang responsif meningkatkan kepuasan. |\n\n---\n\n### Analisis Perasaan Pelanggan\n\n1. **Kepuasan pada logistik**  \n   - Pelanggan menilai proses pengiriman sangat baik (kecepatan 2 hari, kemasan aman). Ini menciptakan kepercayaan terhadap reliability toko.\n\n2. **Frustrasi pada pengalaman pembayaran**  \n   - Aplikasi yang “keluar sendiri” (crash) saat checkout memaksa pelanggan mengulang proses tiga kali. Hal ini menimbulkan rasa **kesal** dan **kelelahan**, terutama karena transaksi merupakan momen penting dalam pengalaman belanja.\n\n3. **Kekecewaan pada promo/voucher**  \n   - Voucher yang tidak dapat dipakai meskipun masih berlaku menambah rasa **ketidakadilan** dan **kecewa**. Pelanggan merasa manfaat yang dijanjikan tidak terealisasi.\n\n4. **Kebahagiaan karena layanan CS**  \n   - Respons cepat dan sikap ramah CS menurunkan tingkat frustrasi secara keseluruhan dan memberi kesan bahwa toko peduli pada masalah pelanggan.\n\n---\n\n### Insight & Rekomendasi\n\n| Area | Insight Utama | Rekomendasi Praktis |\n|------|---------------|--------------------|\n| **Pengiriman** | Kinerja logistik sudah memuaskan. | Pertahankan standar ini; gunakan testimoni “pengiriman cepat” dalam materi pemasaran. |\n| **Stabilitas Aplikasi** | Crash saat checkout mengganggu konversi. | - Lakukan audit performa pada modul pembayaran.<br>- Tambahkan fallback (mis. “Coba lagi” otomatis) untuk mengurangi jumlah percobaan manual.<br>- Uji coba di berbagai perangkat/OS sebelum rilis. |\n| **Voucher / Promo** | Sistem validasi voucher tidak berfungsi sebagaimana mestinya. | - Periksa logik pengecekan masa berlaku dan syarat penggunaan.<br>- Siapkan notifikasi yang jelas bila voucher tidak dapat dipakai, beserta alternatif (mis. kode promo baru). |\n| **Customer Service** | CS memberikan pengalaman positif. | - Dokumentasikan skrip/pendekatan yang berhasil, lalu latih tim baru.<br>- Pertahankan kecepatan respons (target < 5 menit). |\n| **Pengalaman Pelanggan secara keseluruhan** | Kombinasi positif (pengiriman, CS) dan negatif (app crash, voucher). | Fokus pada perbaikan teknis (app & voucher) untuk mengubah frustrasi menjadi kepuasan penuh. |\n\n---\n\n### Kesimpulan\n\nPelanggan secara keseluruhan memiliki **kesan positif** terhadap kecepatan pengiriman, keamanan paket, dan layanan CS yang ramah. Namun, **masalah teknis pada aplikasi checkout** serta **ketidakmampuan menggunakan voucher** menimbulkan **frustrasi dan kekecewaan** yang cukup signifikan. Jika isu‑isu ini diselesaikan, kemungkinan besar pelanggan akan menjadi **promotor** yang merekomendasikan toko kepada orang lain."
  }
}
```

## Prompt C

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

