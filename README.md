# Alfarabi Card API

## Setup
1. Buat database: `createdb alfarabi_card`
2. Copy `.env.example` → `.env`, sesuaikan `DATABASE_URL` & `SECRET_KEY`
3. `python -m venv venv && source venv/bin/activate`
4. `pip install -r requirements.txt`
5. `python seed.py`
6. `fastapi dev app/main.py`

## Akun Demo
| Role | Email | Password | QR Code |
|---|---|---|---|
| Admin | admin@alfarabi.sch.id | admin123 | ADMIN-001 |
| Guru | budi@alfarabi.sch.id | guru123 | GURU-001 |
| Ortu | siti@alfarabi.sch.id | ortu123 | ORTU-001 |
| Murid | andi@alfarabi.sch.id | murid123 | MURID-001 |

## Endpoint Utama
- `POST /api/v1/auth/login` — login, dapat token
- `POST /api/v1/scan` — scan QR (butuh token)
- `GET /api/v1/reports/guru` — laporan guru (admin)
- `GET /api/v1/reports/murid` — laporan murid (ortu/murid/admin)
- `GET /api/v1/reports/notifications` — notifikasi user login

Swagger: http://127.0.0.1:8000/docs

Cara clone repository.

Cara membuat virtual environment & install (pip install -r requirements.txt).

Cara copy .env.example menjadi .env dan menyesuaikan password.

Cara menjalankan python seed.py.

Cara menjalankan server (fastapi dev app/main.py).