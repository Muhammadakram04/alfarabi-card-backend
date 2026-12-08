import enum
from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.orm import relationship
from app.core.database import Base

class UserRole(str, enum.Enum):
    guru = "guru"
    murid = "murid"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    card_qr_code = Column(String, unique=True, index=True, nullable=True)

    # Kolom khusus untuk murid: nomor HP orang tua/wali
    parent_phone = Column(String, nullable=True) 

    attendance_logs = relationship("AttendanceLog", back_populates="user")