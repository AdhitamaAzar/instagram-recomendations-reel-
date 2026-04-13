# 🤖 Sistem Rekomendasi Konten Instagram
### Machine Learning Web App · Tugas Akhir 1 · Kelas XI RPL

---

## 📁 Struktur Folder

```
ig_rekomendasi/
│
├── app.py                          ← Backend Flask (otak program)
├── instagram_usage_lifestyle.csv  ← Dataset (taruh di sini!)
├── model.pkl                      ← Dibuat otomatis saat pertama jalan
│
└── templates/
    └── index.html                 ← Tampilan web
```

---

## ⚡ Cara Menjalankan

### 1. Install library yang dibutuhkan
Buka terminal / CMD, ketik:
```
pip install flask scikit-learn pandas numpy
```

### 2. Taruh file dataset
Salin file `instagram_usage_lifestyle__1_.csv` ke dalam folder `ig_rekomendasi/`

### 3. Jalankan server Flask
```
cd ig_rekomendasi
python app.py
```

### 4. Buka di browser
```
http://localhost:5000
```

---

## 🎯 Cara Kerja

```
User isi form di web
        ↓
Data dikirim ke Flask (app.py) via POST request
        ↓
Model Random Forest memproses data
        ↓
Hasil rekomendasi dikirim balik ke web (JSON)
        ↓
Web menampilkan rekomendasi + grafik probabilitas
```

---

## 📊 Jenis Konten yang Direkomendasikan

| Konten  | Cocok untuk                                    |
|---------|------------------------------------------------|
| Reels   | Yang suka scroll video pendek, banyak di tab Reels |
| Photos  | Yang suka feed estetik, sering like foto        |
| Stories | Yang aktif DM, suka update keseharian           |
| Videos  | Yang suka konten panjang, banyak di Explore     |
| Live    | Yang suka interaksi real-time, banyak DM        |

---

## 🔧 Teknologi yang Digunakan

- **Python** — bahasa pemrograman utama
- **Flask** — framework web untuk Python
- **scikit-learn** — library Machine Learning (Random Forest)
- **pandas / numpy** — pengolahan data
- **HTML + CSS + JavaScript** — tampilan web

---

## ❓ Troubleshooting

**Error "Module not found"**
→ Jalankan `pip install flask scikit-learn pandas numpy`

**Error "File not found: dataset"**
→ Pastikan file CSV ada di folder `ig_rekomendasi/`

**Port sudah dipakai**
→ Ganti port di `app.py` baris terakhir: `app.run(port=8080)`

---

*Dibuat untuk Tugas Akhir 1 · SMK Kelas XI Jurusan RPL*
