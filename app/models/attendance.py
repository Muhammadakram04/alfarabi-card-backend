import enum
from sqlalchemy import Column, Integer, String, ForeignKey, Enum, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class ScanType(str, enum.Enum):
    check_in_pagi = "check_in_pagi"
    check_out_sore = "check_out_sore"
    per_jam_pelajaran = "per_jam_pelajaran"

class AttendanceStatus(str, enum.Enum):
    hadir = "hadir"
    terlambat = "terlambat"

class AttendanceLog(Base):
    __tablename__ = "attendance_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    type = Column(Enum(ScanType), nullable=False)
    subject = Column(String, nullable=True)
    status = Column(Enum(AttendanceStatus), nullable=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="attendance_logs")
    notification = relationship("Notification", back_populates="attendance_log", uselist=False)