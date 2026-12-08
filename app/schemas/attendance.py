from pydantic import BaseModel
from datetime import datetime

class ScanRequest(BaseModel):
    qr_code: str
    type: str
    subject: str | None = None

class ScanResponse(BaseModel):
    status: str
    message: str
    user_name: str
    scan_type: str
    attendance_status: str | None = None
    timestamp: datetime