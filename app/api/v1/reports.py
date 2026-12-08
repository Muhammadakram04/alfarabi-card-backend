from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.deps import require_role, get_current_user
from app.models.attendance import AttendanceLog
from app.models.notification import Notification
from app.models.user import User

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/guru")
def laporan_guru(
    db: Session = Depends(get_db),
    admin: User = Depends(require_role("admin")),
):
    logs = db.query(AttendanceLog).join(User).filter(
        User.role == "guru",
        AttendanceLog.type.in_(["check_in_pagi", "check_out_sore"])
    ).order_by(AttendanceLog.timestamp.desc()).limit(100).all()
    return logs

@router.get("/murid")
def laporan_murid(
    db: Session = Depends(get_db),
    user: User = Depends(require_role("murid", "admin")),
):
    query = db.query(AttendanceLog).join(User)
    if user.role == "murid":
        query = query.filter(AttendanceLog.user_id == user.id)
    return query.order_by(AttendanceLog.timestamp.desc()).limit(100).all()

@router.get("/notifications")
def my_notifications(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if user.role == "admin":
        return db.query(Notification).filter(
            Notification.recipient_role == "admin"
        ).order_by(Notification.created_at.desc()).all()
    elif user.role == "murid":
        # Murid bisa melihat notifikasi yang dikirim ke nomor orang tuanya
        return db.query(Notification).filter(
            Notification.recipient_phone == user.parent_phone
        ).order_by(Notification.created_at.desc()).all()
    
    # Guru tidak punya notifikasi masuk, hanya mengirim
    return []