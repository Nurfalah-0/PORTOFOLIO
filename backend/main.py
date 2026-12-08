"""FastAPI API for the portfolio frontend."""

import os
from datetime import datetime, timezone
from typing import Literal, Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, EmailStr, Field, field_validator



ProjectCategory = Literal["web", "backend", "infrastructure"]

app = FastAPI(title="Portfolio API", version="1.0.0")

allowed_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://localhost:3000,"
        "https://frontend-eight-ebon-96.vercel.app,"
        "https://backend-zeta-khaki-61.vercel.app",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class ContactForm(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    message: str = Field(min_length=10, max_length=2000)

    @field_validator("name", "message", mode="before")
    @classmethod
    def strip_text(cls, value: str) -> str:
        return value.strip() if isinstance(value, str) else value


class Project(BaseModel):
    id: str
    title: str
    description: str
    context: str
    role: str
    problem: str
    solution: str
    category: ProjectCategory
    tech_stack: list[str]
    github_url: Optional[str] = None
    live_url: Optional[str] = None
    featured: bool = False


PROJECTS_DATA = [
    {
        "id": "sistem-akademik-smk",
        "title": "Sistem Akademik SMK",
        "description": "Aplikasi untuk mendukung pengelolaan informasi dan aktivitas akademik sekolah.",
        "context": "Sistem informasi sekolah",
        "role": "Frontend & backend",
        "problem": "Informasi siswa, guru, jadwal, absensi, nilai, dan pengumuman perlu dikelola dalam satu alur.",
        "solution": "Membangun modul pengelolaan siswa, guru, jadwal, absensi, nilai, dan pengumuman dengan Vue, Laravel, dan MySQL.",
        "category": "web",
        "tech_stack": ["Vue 3", "TypeScript", "Laravel", "PHP", "MySQL", "Vite", "Tailwind CSS", "Pinia"],
        "github_url": "https://github.com/Nurfalah-0/Sistem-Akademik-SMK",
        "featured": True,
    },
    {
        "id": "segizi",
        "title": "NutriFlow (SeGizi)",
        "description": "Platform resep sehat dengan filter nutrisi, kalkulator BMI dan kalori, serta artikel edukasi.",
        "context": "Proyek capstone · Dicoding Coding Camp by DBS Foundation",
        "role": "Frontend",
        "problem": "Pengguna perlu mencari resep sehat sekaligus memahami informasi nutrisi dan kebutuhan kalorinya.",
        "solution": "Menyediakan filter resep berdasarkan nutrisi, kalkulator BMI dan kalori, serta artikel edukasi.",
        "category": "web",
        "tech_stack": ["Laravel", "Vue 3", "Inertia.js", "PHP", "MySQL"],
        "github_url": "https://github.com/Nurfalah-0/SeGizi_Capstone",
        "live_url": "https://segizi.vercel.app",
        "featured": True,
    },
    {
        "id": "e-perpus",
        "title": "E-Perpus",
        "description": "Sistem perpustakaan untuk katalog buku, anggota, peminjaman, pengembalian, dan pengelolaan koleksi.",
        "context": "Proyek UKK",
        "role": "Laravel full-stack",
        "problem": "Pengelolaan katalog, anggota, dan sirkulasi buku membutuhkan alur yang terpusat.",
        "solution": "Mencatat peminjaman dan pengembalian, memperbarui stok buku tersedia, serta menghitung denda keterlambatan Rp1.000 per hari.",
        "category": "web",
        "tech_stack": ["Laravel 12", "PHP", "Tailwind CSS", "Vite"],
        "github_url": "https://github.com/Nurfalah-0/e_perpus",
    },
    {
        "id": "school-web",
        "title": "School Web",
        "description": "Website sekolah dengan frontend Vue dan backend Laravel, dibuat untuk kompetisi JHIC.",
        "context": "Proyek lomba JHIC",
        "role": "DevOps & system administration",
        "problem": "Website sekolah perlu dijalankan dan dikelola untuk kebutuhan kompetisi JHIC.",
        "solution": "Menjalankan frontend dan backend melalui Docker Compose, dengan Redis untuk cache, session, dan queue serta worker Laravel terpisah.",
        "category": "web",
        "tech_stack": ["Vue.js", "Laravel", "PHP", "MySQL", "Redis", "Docker"],
        "github_url": "https://github.com/Nurfalah-0/school-web",
    },
]


@app.get("/")
async def api_root():
    return {
        "name": "Portfolio API",
        "status": "ok",
        "health": "/api/health",
        "projects": "/api/projects",
        "docs": "/docs",
    }


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()}


@app.get("/api/projects", response_model=list[Project])
async def get_projects(
    category: Optional[ProjectCategory] = Query(
        None, description="Filter by project category"
    ),
    featured: Optional[bool] = Query(None, description="Filter featured projects"),
):
    projects = [Project(**project) for project in PROJECTS_DATA]
    if category is not None:
        projects = [project for project in projects if project.category == category]
    if featured is not None:
        projects = [project for project in projects if project.featured == featured]
    return projects


@app.post("/api/contact")
async def submit_contact(form: ContactForm):
    # This starter validates and accepts messages but does not persist or forward them.
    return {
        "status": "accepted",
        "message": "Pesan diterima. Hubungkan penyimpanan atau notifikasi untuk menindaklanjuti.",
    }
