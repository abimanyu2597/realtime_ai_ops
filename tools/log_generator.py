import time
import random
from datetime import datetime

LOG_FILE = "app.log"

LEVELS = ["INFO", "INFO", "INFO", "WARN", "ERROR"]
ERRORS = [
    "Database timeout while fetching user profile",
    "Upstream service returned 502 Bad Gateway",
    "Rate limit exceeded for /v1/predict",
    "NullPointer-like exception in feature pipeline",
    "Traceback: ValueError: invalid literal for int()",
]

PATHS = ["/health", "/v1/predict", "/v1/search", "/login", "/checkout"]

def line(level: str) -> str:
    ts = datetime.utcnow().isoformat()
    path = random.choice(PATHS)
    latency = int(random.lognormvariate(4.2, 0.25))  # ms-ish
    status = 200 if level in ("INFO",) else (429 if "Rate" in random.choice(ERRORS) else random.choice([500, 502, 503]))
    msg = f"{ts} {level} path={path} status={status} latency_ms={latency}"
    if level == "ERROR":
        msg += f" msg='{random.choice(ERRORS)}'"
    return msg

if __name__ == "__main__":
    print(f"Writing logs to {LOG_FILE} ... Ctrl+C to stop")
    while True:
        lvl = random.choice(LEVELS)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line(lvl) + "\n")
        time.sleep(0.4)
