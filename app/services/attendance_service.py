from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.user import User, UserRole
from app.models.attendance import AttendanceLog, ScanType, AttendanceStatus
from app.models.notification import Notification, RecipientRole
from app.schemas.attendance import ScanRequest
from app.utils.time_checker import determine_status

def process_scan(db: Session, payload: ScanRequest) -> AttendanceLog:
    user = db.query(User).filter(User.card_qr_code == payload.qr_code).first()
    if not user:
        raise HTTPException(status_code=404, detail="QR Code tidak dikenali")

    if payload.type not in [t.value for t in ScanType]:
        raise HTTPException(status_code=400, detail="Tipe scan tidak valid")

    # Status hanya untuk guru pada check-in/check-out
    status_value = None
    if user.role == UserRole.guru and payload.type in ("check_in_pagi", "check_out_sore"):
        status_value = AttendanceStatus(determine_status(payload.type))

    log = AttendanceLog(
        user_id=user.id,
        type=ScanType(payload.type),
        subject=payload.subject,
        status=status_value,
    )
    db.add(log)
    db.flush()

    _create_notifications(db, user, log)

    db.commit()
    db.refresh(log)
    return log


def _create_notifications(db: Session, user: User, log: AttendanceLog):
    if user.role == UserRole.guru:
        if log.type in [ScanType.check_in_pagi, ScanType.check_out_sore]:
            status_text = ""
            if log.type == ScanType.check_in_pagi:
                if log.status == AttendanceStatus.terlambat:
                    status_text = " (TERLAMBAT)"
                else:
                    status_text = " (Tepat waktu)"

            db.add(Notification(
                attendance_log_id=log.id,
                recipient_role=RecipientRole.admin,
                message=f"Guru {user.name} melakukan {log.type.value}{status_text}",
            ))

    elif user.role == UserRole.murid:
        # Cek apakah murid punya nomor orang tua
        if user.parent_phone:
            db.add(Notification(
                attendance_log_id=log.id,
                recipient_phone=user.parent_phone,
                recipient_role=RecipientRole.orang_tua,
                message=f"Anak Anda {user.name} melakukan {log.type.value}"
                        + (f" pada mata pelajaran {log.subject}" if log.subject else ""),
            ))
        else:
            print(f"Warning: Murid {user.name} tidak memiliki parent_phone, notif tidak dikirim.")