import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).parent / "phishing_checker.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS url_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            verdict TEXT NOT NULL,
            score INTEGER NOT NULL,
            reasons TEXT,
            checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_check(result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO url_history (url, verdict, score, reasons)
        VALUES (?, ?, ?, ?)
    """, (
        result["url"],
        result["verdict"],
        result["score"],
        json.dumps(result.get("reasons", []))
    ))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, url, verdict, score, reasons, checked_at
        FROM url_history
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row["id"],
            "url": row["url"],
            "verdict": row["verdict"],
            "score": row["score"],
            "reasons": json.loads(row["reasons"] or "[]"),
            "checked_at": row["checked_at"]
        }
        for row in rows
    ]