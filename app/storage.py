"""Tiny SQLite store for anonymous helpful / not-helpful votes. No personal data."""
import os, sqlite3, tempfile, threading, time
from pathlib import Path

DB = os.getenv("DB_PATH", str(Path(tempfile.gettempdir()) / "rehnuma.db"))
_lock = threading.Lock()


def _conn():
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS feedback(id INTEGER PRIMARY KEY, service_id TEXT, helpful INTEGER, ts REAL)")
    return c


def add_feedback(service_id: str, helpful: bool) -> None:
    with _lock, _conn() as c:
        c.execute("INSERT INTO feedback(service_id, helpful, ts) VALUES(?,?,?)", (service_id, int(helpful), time.time()))


def stats() -> dict:
    with _lock, _conn() as c:
        rows = c.execute("SELECT service_id, SUM(helpful), COUNT(*) FROM feedback GROUP BY service_id").fetchall()
    return {"by_service": {r[0]: {"helpful": r[1], "total": r[2]} for r in rows},
            "total": sum(r[2] for r in rows), "helpful": sum(r[1] for r in rows)}
