from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.attendance import ScanRequest, ScanResponse
from app.services.attendance_service import process_scan

router = APIRouter(prefix="/scan", tags=["Scan"])

@router.post("", response_model=ScanResponse)
def scan_qr(
    payload: ScanRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    log = process_scan(db, payload)
    return ScanResponse(
        status="success",
        message="Absensi berhasil dicatat",
        user_name=log.user.name,
        scan_type=log.type.value,
        attendance_status=log.status.value if log.status else None,
        timestamp=log.timestamp,
    )