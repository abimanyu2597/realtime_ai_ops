import numpy as np
from core.db import execute, fetchall
from datetime import datetime, timezone

def psi(ref: np.ndarray, cur: np.ndarray, bins: int = 10) -> float:
    ref = ref[~np.isnan(ref)]
    cur = cur[~np.isnan(cur)]
    if len(ref) < 200 or len(cur) < 200:
        return float("nan")
    qs = np.quantile(ref, np.linspace(0, 1, bins + 1))
    qs[0], qs[-1] = -np.inf, np.inf
    ref_counts, _ = np.histogram(ref, bins=qs)
    cur_counts, _ = np.histogram(cur, bins=qs)
    ref_pct = (ref_counts / max(ref_counts.sum(), 1)).clip(1e-6, 1)
    cur_pct = (cur_counts / max(cur_counts.sum(), 1)).clip(1e-6, 1)
    return float(np.sum((cur_pct - ref_pct) * np.log(cur_pct / ref_pct)))

def insert_metric(model: str, p95_latency_ms: float, error_rate: float, drift_score: float):
    ts = datetime.now(timezone.utc).isoformat()
    execute(
        "INSERT INTO ml_metrics(ts, model, p95_latency_ms, error_rate, drift_score) VALUES (?, ?, ?, ?, ?)",
        (ts, model, float(p95_latency_ms), float(error_rate), float(drift_score)),
    )

def read_metrics(model: str, limit: int = 300):
    rows = fetchall(
        "SELECT ts, p95_latency_ms, error_rate, drift_score FROM ml_metrics WHERE model=? ORDER BY id DESC LIMIT ?",
        (model, limit),
    )
    return list(reversed(rows))