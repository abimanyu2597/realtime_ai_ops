import sqlite3
from pathlib import Path

DB_DIR = Path("data")
DB_DIR.mkdir(exist_ok=True)
DB_PATH = DB_DIR / "app.db"

def _conn():
    c = sqlite3.connect(DB_PATH, check_same_thread=False)
    c.execute("PRAGMA journal_mode=WAL;")
    return c

def init_db():
    c = _conn()
    c.execute("""
      CREATE TABLE IF NOT EXISTS alerts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT NOT NULL,
        source TEXT NOT NULL,
        severity TEXT NOT NULL,
        title TEXT NOT NULL,
        details TEXT
      )
    """)
    c.execute("""
      CREATE TABLE IF NOT EXISTS ml_metrics(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT NOT NULL,
        model TEXT NOT NULL,
        p95_latency_ms REAL,
        error_rate REAL,
        drift_score REAL
      )
    """)
    c.commit()
    c.close()

def execute(sql: str, params: tuple = ()):
    c = _conn()
    c.execute(sql, params)
    c.commit()
    c.close()

def fetchall(sql: str, params: tuple = ()):
    c = _conn()
    rows = c.execute(sql, params).fetchall()
    c.close()
    return rows