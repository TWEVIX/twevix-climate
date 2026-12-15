import hashlib
from datetime import datetime, timezone

def generate_pulse_receipt(prefix: str, payload: str) -> str:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    digest = hashlib.sha256(f"{prefix}|{ts}|{payload}".encode()).hexdigest().upper()
    return f"{prefix}-2026-{digest[:12]}...{digest[-4:]} (UTC {ts})"
