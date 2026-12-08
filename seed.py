from app.core.database import SessionLocal, Base, engine
from app.core.security import hash_password
from app.models.user import User, UserRole
from app.models import user, attendance, notification

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    if db.query(User).count() > 0:
        print("Data sudah ada, seed dilewati.")
        db.close()
        return

    admin = User(
        name="Admin Alfarabi",
        email="admin@alfarabi.sch.id",
        password_hash=hash_password("admin123"),
        role=UserRole.admin,
        card_qr_code="ADMIN-001",
    )
    db.add(admin)

    guru = User(
        name="Budi Santoso",
        email="budi@alfarabi.sch.id",
        password_hash=hash_password("guru123"),
        role=UserRole.guru,
        card_qr_code="GURU-001",
    )
    db.add(guru)

    murid = User(
        name="Andi Pratama",
        email="andi@alfarabi.sch.id",
        password_hash=hash_password("murid123"),
        role=UserRole.murid,
        card_qr_code="MURID-001",
        parent_phone="081234567890", # Nomor ortu Andi
    )
    db.add(murid)

    db.commit()
    db.close()
    print("Seed selesai. Akun contoh:")
    print("  admin@alfarabi.sch.id / admin123 (ADMIN-001)")
    print("  budi@alfarabi.sch.id  / guru123  (GURU-001)")
    print("  andi@alfarabi.sch.id  / murid123 (MURID-001) - Ortu: 081234567890")

if __name__ == "__main__":
    seed()