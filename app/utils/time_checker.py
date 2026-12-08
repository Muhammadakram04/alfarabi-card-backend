from datetime import datetime, time
from zoneinfo import ZoneInfo
from app.core.config import settings

def now_local() -> datetime:
    return datetime.now(ZoneInfo(settings.TIMEZONE))

def _parse_deadline(hhmm: str) -> time:
    h, m = map(int, hhmm.split(":"))
    return time(hour=h, minute=m)

def determine_status(scan_type: str) -> str:
    """
    HANYA check_in_pagi yang bisa 'terlambat'.
    - check_in_pagi : 'hadir' jika <= CHECK_IN_DEADLINE, 'terlambat' jika lewat
    - check_out_sore: selalu 'hadir'
    - per_jam_pelajaran: selalu 'hadir'
    """
    if scan_type != "check_in_pagi":
        return "hadir"

    deadline = _parse_deadline(settings.CHECK_IN_DEADLINE)
    current = now_local().time()
    return "hadir" if current <= deadline else "terlambat"