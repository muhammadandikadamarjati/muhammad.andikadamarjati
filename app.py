from flask import Flask, render_template, jsonify

app = Flask(__name__)

# ─── DATA PORTOFOLIO ───────────────────────────────────────────────────────────
PROFILE = {
    "name": "Muhammad Andika Damarjati",
    "title": "IT infrastructure and IT service management professional",
    "tagline": "Passionate professional | Tegal, Indonesia",
    "email": "muh.andikadamarjati@gmail.com",
    "linkedin": "https://www.linkedin.com/in/muhammad-andika-damarjati/",
    "github": "https://github.com/muhammadandikadamarjati",
    
    "bio": (
        "Seorang mahasiswa Teknik Informatika yang ambisius dengan spesialisasi dalam Pengembangan Perangkat Lunak dan Manajemen Data.  "
        "Saya memadukan keahlian teknis dalam Pengembangan Frontend dengan landasan profesional yang kokoh, yang dibangun melalui proyek-proyek nyata dan pengalaman magang di instansi pemerintah. "
        "melalui kolaborasi dan kepemimpinan yang kuat. Sesuaikan bagian ini dengan "
        "ringkasan profil LinkedIn Anda."
    ),
}

EXPERIENCES = [
    {
        "role": "IT INFRASTRUCTUR AND IT SUPPORT STAFF",
        "company": "Dinas Komunikasi dan Informatika Kota Tegal",
        "period": "2022 - 2023",
        "location": "Tegal, Indonesia",
        "desc": (
            "Memperbaiki masalah jaringan di lingkungan kantor Pemerintah Kota Tegal,"
            "Memantau lalu lintas jaringan untuk mendeteksi adanya anomali atau ketidaknormalan,"
            "Melaporkan lalu lintas jaringan masuk dan keluar yang digunakan di lingkungan Pemerintah Kota Tegal."
        ),
        "tags": ["Communication", "Research", "Development"],
    },
]

EDUCATION = [
    {
        "degree": "Teknik Informatika",
        "institution": "Universitas Harkat Negeri Tegal",
        "period": "2025 – 2029",
        "desc": "Deskripsikan fokus studi, skripsi, atau prestasi akademik Anda.",
    },
]

CERTIFICATIONS = [
    {"name": "Certificate AI Productivity and AI API Integration for Developers", "issuer": "Hacktiv8 Indonesia", "year": "2026"},
    {"name": "Certified Huawei Data Organization", "issuer": "Huawei", "year": "2025"},
    {"name": "Certified Huawei Python Programming", "issuer": "Huawei", "year": "2025"},
]

SKILLS = {
    "Technical": ["System Administrasi", "IT Infrastruktur", "Frontend Developer", "Microsoft Office", "MYSQL, Postgresql"],
    "Professional": ["Leadership", "Communication", "Project Management", "Analytical Thinking"],
    "Languages": ["Bahasa Indonesia (Native)", "English (Professional)"],
}

PROJECTS = [
    {
        "title": "Wedding Invitation | 2025",
        "desc": "Proyek pembuatan undangan pernikahan digital yang menampilkan keahlian saya dalam desain dan pengembangan frontend. Proyek ini mencerminkan kreativitas dan kemampuan saya untuk menggabungkan estetika dengan fungsionalitas.",
        "tags": ["Strategy", "Innovation"],
        "link": "#",
    }
    
]

# ─── ROUTES ───────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template(
        "index.html",
        profile=PROFILE,
        experiences=EXPERIENCES,
        education=EDUCATION,
        certifications=CERTIFICATIONS,
        skills=SKILLS,
        projects=PROJECTS,
    )

@app.route("/api/data")
def api_data():
    return jsonify({
        "profile": PROFILE,
        "experiences": EXPERIENCES,
        "education": EDUCATION,
        "certifications": CERTIFICATIONS,
        "skills": SKILLS,
        "projects": PROJECTS,
    })

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
