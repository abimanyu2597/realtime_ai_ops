from pathlib import Path
from collections import deque
import re

def tail_lines(path: str, n: int = 300) -> list[str]:
    p = Path(path)
    if not p.exists():
        return []
    dq = deque(maxlen=n)
    with p.open("r", errors="ignore") as f:
        for line in f:
            dq.append(line.rstrip("\n"))
    return list(dq)

def detect_incident(lines: list[str], regex: str) -> tuple[bool, str]:
    if not lines:
        return False, ""
    rx = re.compile(regex)
    window = lines[-80:]
    hits = [ln for ln in window if rx.search(ln)]
    return (len(hits) > 0), (hits[-1] if hits else "")