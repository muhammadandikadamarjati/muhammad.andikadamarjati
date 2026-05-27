# 🌟 Portfolio Website — Muhammad Andika Damarjati

Website portofolio profesional berbasis **Flask** (Python) dengan tampilan modern dark luxury.

---

## 📁 Struktur Proyek

```
portfolio/
├── app.py                  ← Backend Flask + semua data portofolio
├── requirements.txt        ← Dependensi Python
├── README.md
├── templates/
│   └── index.html          ← Template HTML utama
└── static/
    ├── css/
    │   └── style.css       ← Desain & animasi
    └── js/
        └── main.js         ← Interaksi & efek
```

---

## 🚀 Cara Menjalankan

### 1. Install dependensi
```bash
pip install -r requirements.txt
```

### 2. Jalankan server
```bash
python app.py
```

### 3. Buka browser
```
http://localhost:5000
```

---

## ✏️ Cara Mengubah Data

Semua data portofolio ada di **`app.py`**, pada bagian atas file:

| Variabel         | Isi                                      |
|------------------|------------------------------------------|
| `PROFILE`        | Nama, jabatan, bio, email, link sosial   |
| `EXPERIENCES`    | Pengalaman kerja (role, company, desc)   |
| `EDUCATION`      | Riwayat pendidikan                       |
| `CERTIFICATIONS` | Sertifikasi yang dimiliki                |
| `SKILLS`         | Keahlian berdasarkan kategori            |
| `PROJECTS`       | Proyek atau inisiatif unggulan           |

Cukup edit nilai-nilai tersebut, lalu refresh browser — tidak perlu restart server jika `debug=True`.

---

## 🎨 Fitur Desain

- ✅ **Dark luxury aesthetic** dengan palet emas dan hitam
- ✅ **Custom cursor** dengan trail animation
- ✅ **Parallax orbs** yang merespons gerakan mouse
- ✅ **Scroll reveal** untuk setiap elemen
- ✅ **Counter animation** pada statistik
- ✅ **Timeline** interaktif untuk pengalaman kerja
- ✅ **Hover glow** pada kartu-kartu konten
- ✅ **Fully responsive** (mobile, tablet, desktop)
- ✅ **Smooth navigation** dengan highlight aktif

---

## 🌐 Deploy ke Production

Untuk deploy ke server (misalnya di VPS atau cloud):

```bash
# Install gunicorn
pip install gunicorn

# Jalankan dengan gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Rekomendasi: gunakan **Nginx** sebagai reverse proxy di depan Gunicorn.

---

Made with ❤️ using Flask + HTML + CSS + JS
