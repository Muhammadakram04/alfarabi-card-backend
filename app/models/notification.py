import enum
from sqlalchemy import Column, Integer, String, ForeignKey, Enum, Boolean, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class RecipientRole(str, enum.Enum):
    admin = "admin"
    orang_tua = "orang_tua"

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    attendance_log_id = Column(Integer, ForeignKey("attendance_logs.id"), nullable=False)
    recipient_id = Column(Integer, ForeignKey("users.id"), nullable=True) # Untuk admin
    recipient_phone = Column(String, nullable=True) # Untuk orang tua (diambil dari murid)
    recipient_role = Column(Enum(RecipientRole), nullable=False)
    message = Column(String, nullable=False)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    attendance_log = relationship("AttendanceLog", back_populates="notification")