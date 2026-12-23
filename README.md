# 🎬 YouTube Prompt Library

Kumpulan 7 prompt terstruktur untuk membangun, mengembangkan, memproduksi, dan memonetisasi kanal YouTube dari nol hingga membaca analitik secara profesional—dilengkapi skrip generator Python serta template kalender konten dan pelacak metrik.

---

## 📂 Struktur Repositori

```text
YouTube-Project/
├── README.md                              # Dokumentasi utama repositori
├── LICENSE                                # Lisensi MIT
├── .gitignore                             # Daftar file yang diabaikan Git
├── prompts/                               # 7 prompt terpisah per topik
│   ├── 01-rencana-kanal.md
│   ├── 02-pilih-niche.md
│   ├── 03-skrip-viral-hook-thumbnail.md
│   ├── 04-algoritma-pertumbuhan.md
│   ├── 05-produksi-cepat-ai.md
│   ├── 06-rencana-monetisasi.md
│   └── 07-analisis-analitik.md
├── scripts/
│   └── generate-prompt.py                 # Skrip CLI otomatis
└── templates/
    ├── analytics-tracker.csv              # Template pencatatan metrik YouTube
    └── content-calendar.md                # Template jadwal unggah mingguan
```
---

## 📑 Daftar Prompt

1. [Rencana Kanal YouTube Anda](prompts/01-rencana-kanal.md) — Strategi peluncuran dari nol hingga monetisasi.
2. [Pilih Niche](prompts/02-pilih-niche.md) — Riset pasar, evaluasi persaingan, dan 100 ide video.
3. [Buat Skrip Viral, Hook, dan Thumbnail](prompts/03-skrip-viral-hook-thumbnail.md) — Kerangka konten untuk menaikkan CTR dan retensi.
4. [Pahami Pertumbuhan YouTube dan Algoritmanya](prompts/04-algoritma-pertumbuhan.md) — Strategi optimasi tayang, rekomendasi, dan konversi subscriber.
5. [Produksi Video 3x Lebih Cepat](prompts/05-produksi-cepat-ai.md) — Alur kerja produksi berbantuan AI dari riset hingga repurposing.
6. [Buat Rencana Monetisasi Anda](prompts/06-rencana-monetisasi.md) — Strategi pendapatan dari YPP, sponsor, produk digital, dan komunitas.
7. [Baca Analitik Anda Seperti Seorang Pro](prompts/07-analisis-analitik.md) — Sistem pemantauan dan evaluasi performa mingguan/bulanan.

---

## 🚀 Cara Menggunakan

### 1. Cara Manual (Copy-Paste)
Buka salah satu file di dalam folder [`prompts/`](prompts/), salin isinya, lalu tempelkan ke asisten AI favorit kamu bersama detail niche/channel milikmu.

### 2. Menggunakan Skrip Otomatis (`generate-prompt.py`)
Pastikan Python 3 sudah terpasang (bisa dijalankan di PC maupun di **Termux** Android):

```bash
git clone https://github.com/Swelly29/YouTube-Project.git
cd YouTube-Project
python3 scripts/generate-prompt.py
```

Ikuti instruksi di layar untuk memilih nomor prompt (1–7) dan memasukkan konteks channel kamu. Hasil prompt siap pakai akan otomatis tersimpan ke file **`hasil-prompt.md`**.

---

## 📊 Template Pendukung

* **Analitik:** Gunakan [`templates/analytics-tracker.csv`](templates/analytics-tracker.csv) (bisa dibuka di Google Sheets atau Excel) untuk mencatat metrik *Impressions*, *CTR*, *Durasi Tonton*, *Retensi*, dan *Pendapatan* sebelum dianalisis menggunakan Prompt #7.
* **Kalender Konten:** Gunakan [`templates/content-calendar.md`](templates/content-calendar.md) untuk merencanakan jadwal unggah dan melacak progres produksi mingguan (mendukung Prompt #1 dan #5).

---

## 📄 Lisensi
Proyek ini menggunakan [Lisensi MIT](LICENSE). Bebas digunakan, dimodifikasi, dan dikembangkan sesuai kebutuhan.
