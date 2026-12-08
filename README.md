# Portfolio: Vue 3 + FastAPI

Starter monorepo untuk portofolio pribadi. Frontend adalah SPA Vue 3/Vite yang di-host di Vercel; backend FastAPI berjalan sebagai layanan terpisah.

## Arsitektur dan struktur

```text
.
├── frontend/
│   ├── src/
│   │   ├── api/             # Klien HTTP ke FastAPI
│   │   ├── components/      # Hero, About, Skills, Projects, Contact
│   │   ├── router/           # Vue Router
│   │   └── views/            # Halaman
│   ├── .env.example
│   └── package.json
├── backend/
│   ├── main.py              # FastAPI app dan endpoint /api/*
│   ├── .env.example
│   └── requirements.txt
└── vercel.json              # Layanan Vercel dan routing frontend/API
```

Komponen Vue memakai Composition API. `PROJECTS_DATA` di `backend/main.py` berisi empat repo GitHub yang dikurasi. Data disajikan dari API tanpa GitHub token atau permintaan dinamis ke GitHub saat halaman dibuka. Untuk menambah proyek, isi judul, deskripsi faktual, konteks, kategori, stack, dan URL; tambahkan URL demo hanya bila tersedia. Filter kategori yang tampil mengikuti proyek saat ini (`web`); endpoint juga tetap menerima kategori `backend` dan `infrastructure` untuk proyek mendatang. Filter `featured` tersedia pada endpoint. CORS hanya mengizinkan origin yang tercantum di `ALLOWED_ORIGINS`.

| Proyek | Repo | Stack utama |
|---|---|---|
| Sistem Akademik SMK | [GitHub](https://github.com/Nurfalah-0/Sistem-Akademik-SMK) | Vue, TypeScript, Pinia |
| NutriFlow (SeGizi) | [GitHub](https://github.com/Nurfalah-0/SeGizi_Capstone) · [Demo](https://segizi.vercel.app) | Laravel, Vue, Inertia |
| E-Perpus | [GitHub](https://github.com/Nurfalah-0/e_perpus) | Laravel, PHP, Tailwind |
| School Web | [GitHub](https://github.com/Nurfalah-0/school-web) | Vue, Laravel, MySQL |

## Jalankan lokal

Terminal pertama:

```powershell
cd frontend
Copy-Item .env.example .env
npm ci
npm run dev
```

Terminal kedua:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn main:app --reload --port 8000
```

Vite meneruskan `/api` ke `http://localhost:8000` saat pengembangan. Contoh lokal `.env` frontend dapat menggunakan `VITE_API_BASE_URL=/api`; nilai ini bukan secret. Backend membaca `ALLOWED_ORIGINS` dari environment.

## Endpoint

- `GET /api/health` — status dan timestamp UTC.
- `GET /api/projects?category=web&featured=true` — daftar proyek; kedua filter opsional.
- `POST /api/contact` — JSON `{ "name": "...", "email": "...", "message": "..." }`, divalidasi Pydantic.

**Batasan starter:** proyek masih berupa data statis. Endpoint kontak memvalidasi dan menerima pesan, tetapi tidak menyimpan atau meneruskannya. Sebelum mengandalkan formulir di situs publik, sambungkan handler ke database terkelola atau penyedia email/webhook. Jangan menyimpan data kontak pada filesystem atau memori function serverless.

## Deploy

### Deploy ke Vercel

Impor repo ke Vercel dengan **Root Directory** di root repo agar konfigurasi multi-service pada `vercel.json` digunakan. Deploy ini menjalankan dua layanan di satu project dan domain:

- `frontend` memakai Vite dan menerima trafik publik pada `/` (termasuk fallback SPA Vue Router).
- `backend` memakai FastAPI dan menerima trafik publik pada `/api/*`.

Rewrite API mempertahankan path `/api`, sesuai route FastAPI (`/api/health`, `/api/projects`, dan `/api/contact`). Frontend menggunakan URL relatif `/api`, jadi tidak perlu URL backend terpisah atau environment variable tambahan di Vercel. Untuk lokal, Vite meneruskan `/api` ke `http://localhost:8000`.

Jika mengubah URL API melalui environment variable, atur sebelum build:

```text
VITE_API_BASE_URL=/api
```

Tidak ada binding antar-service saat ini: frontend memanggil path API publik dari browser, sedangkan backend tidak memanggil frontend. Request `/api` dan halaman frontend berasal dari domain yang sama sehingga tidak memerlukan konfigurasi CORS untuk alur ini. Nilai `VITE_*` masuk ke bundle browser dan harus dianggap publik; simpan token, kredensial database, maupun secret lain hanya di environment backend.

## Peningkatan berikutnya

- Simpan proyek di PostgreSQL/CMS jika kontennya perlu diubah tanpa deploy.
- Integrasikan penyimpanan kontak dan email/webhook dengan kredensial yang hanya berada di backend.
- Tambahkan rate limiting dan proteksi spam pada endpoint kontak sebelum menerima trafik publik.
