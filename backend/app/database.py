"""SQLite database helpers for the Customer Support Agent."""

import re
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from backend.app.config import settings

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = PROJECT_ROOT / "database" / "schema.sql"
SEED_PATH = PROJECT_ROOT / "database" / "seed.sql"


def initialize_database() -> None:
    """Create the SQLite database, schema and sample data if needed."""
    settings.DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(settings.DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        customer_count = conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
        if customer_count == 0:
            conn.executescript(SEED_PATH.read_text(encoding="utf-8"))
        conn.commit()


@contextmanager
def get_db_connection() -> Iterator[sqlite3.Connection]:
    """Yield a configured SQLite connection and always close it."""
    settings.DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(settings.DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 30000")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _sqlite_query(query: str) -> str:
    """Translate the project's former psycopg %s placeholders to SQLite ?."""
    return re.sub(r"%s", "?", query)


def run_query(query: str, params: tuple = ()) -> list[dict]:
    """Run a parameterized SELECT and return rows as dictionaries."""
    with get_db_connection() as conn:
        cursor = conn.execute(_sqlite_query(query), params)
        return [dict(row) for row in cursor.fetchall()]


def run_write(query: str, params: tuple = ()) -> int:
    """Run a parameterized write and return its inserted ID or row count."""
    with get_db_connection() as conn:
        cursor = conn.execute(_sqlite_query(query), params)
        if cursor.description:
            row = cursor.fetchone()
            return int(row[0]) if row else cursor.lastrowid
        return cursor.rowcount
