from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.models import user, attendance, notification  # noqa: F401 — agar tabel terdeteksi
from app.api.v1 import auth, scan, reports

# Untuk development: auto-create tabel
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Alfarabi Card API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(scan.router, prefix="/api/v1")
app.include_router(reports.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Alfarabi Card API berjalan"}