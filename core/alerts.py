from datetime import datetime, timezone
from core.db import execute, fetchall

def push_alert(source: str, severity: str, title: str, details: str = ""):
    ts = datetime.now(timezone.utc).isoformat()
    execute(
        "INSERT INTO alerts(ts, source, severity, title, details) VALUES (?, ?, ?, ?, ?)",
        (ts, source, severity, title, details),
    )

def recent_alerts(limit: int = 50):
    rows = fetchall(
        "SELECT ts, source, severity, title, details FROM alerts ORDER BY id DESC LIMIT ?",
        (limit,),
    )
    return rows