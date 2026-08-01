"""
SQLite database layer for the Code Practice Platform.

Handles connection management, schema creation, and seeding exercises.
All application data (users, exercises, progress) lives in one SQLite file.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Optional

# Project root = parent of the database/ package
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "practice.db"


def get_connection(db_path: Optional[Path] = None) -> sqlite3.Connection:
    """
    Open a SQLite connection with sensible defaults.

    - row_factory enables dict-like access: row["column"]
    - foreign_keys enforced
    """
    path = db_path or DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    """Create tables if they do not already exist; migrate older schemas."""
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL DEFAULT '',
            browser_token TEXT UNIQUE,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            exercise_type TEXT NOT NULL CHECK (exercise_type IN ('sql', 'python')),
            difficulty TEXT NOT NULL CHECK (difficulty IN ('Beginner', 'Intermediate', 'Advanced')),
            points INTEGER NOT NULL DEFAULT 10,
            starter_code TEXT NOT NULL DEFAULT '',
            hint TEXT NOT NULL DEFAULT '',
            expected_result TEXT NOT NULL DEFAULT '{}',
            test_config TEXT NOT NULL DEFAULT '{}',
            sort_order INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            exercise_id INTEGER NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            attempts INTEGER NOT NULL DEFAULT 0,
            completed_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id) ON DELETE CASCADE,
            UNIQUE (user_id, exercise_id)
        );

        CREATE INDEX IF NOT EXISTS idx_exercises_type ON exercises(exercise_type);
        CREATE INDEX IF NOT EXISTS idx_exercises_difficulty ON exercises(difficulty);
        CREATE INDEX IF NOT EXISTS idx_progress_user ON user_progress(user_id);
        """
    )

    # Migrate DBs created before browser-token identity
    cols = {
        row[1] for row in conn.execute("PRAGMA table_info(users)").fetchall()
    }
    if "browser_token" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN browser_token TEXT")
    conn.execute(
        "CREATE UNIQUE INDEX IF NOT EXISTS idx_users_browser_token "
        "ON users(browser_token)"
    )
    conn.commit()


def seed_exercises(conn: sqlite3.Connection) -> int:
    """
    Insert exercise definitions if they are not already present (by slug).
    Returns the number of newly inserted exercises.
    """
    from exercises.sql_exercises import SQL_EXERCISE_DEFS
    from exercises.python_exercises import PYTHON_EXERCISE_DEFS

    all_defs = SQL_EXERCISE_DEFS + PYTHON_EXERCISE_DEFS
    inserted = 0
    for ex in all_defs:
        existing = conn.execute(
            "SELECT id FROM exercises WHERE slug = ?", (ex["slug"],)
        ).fetchone()
        if existing:
            # Keep content fresh for development: update description/code if changed
            conn.execute(
                """
                UPDATE exercises SET
                    title = ?, description = ?, exercise_type = ?, difficulty = ?,
                    points = ?, starter_code = ?, hint = ?, expected_result = ?,
                    test_config = ?, sort_order = ?
                WHERE slug = ?
                """,
                (
                    ex["title"],
                    ex["description"],
                    ex["exercise_type"],
                    ex["difficulty"],
                    ex["points"],
                    ex["starter_code"],
                    ex["hint"],
                    json.dumps(ex["expected_result"]),
                    json.dumps(ex["test_config"]),
                    ex["sort_order"],
                    ex["slug"],
                ),
            )
            continue

        conn.execute(
            """
            INSERT INTO exercises (
                slug, title, description, exercise_type, difficulty, points,
                starter_code, hint, expected_result, test_config, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                ex["slug"],
                ex["title"],
                ex["description"],
                ex["exercise_type"],
                ex["difficulty"],
                ex["points"],
                ex["starter_code"],
                ex["hint"],
                json.dumps(ex["expected_result"]),
                json.dumps(ex["test_config"]),
                ex["sort_order"],
            ),
        )
        inserted += 1

    conn.commit()
    return inserted


def init_db(db_path: Optional[Path] = None) -> sqlite3.Connection:
    """
    Initialize the database: create directories, schema, and seed exercises.
    Safe to call on every app start (idempotent).
    """
    conn = get_connection(db_path)
    init_schema(conn)
    seed_exercises(conn)
    return conn


def row_to_dict(row: Optional[sqlite3.Row]) -> Optional[dict[str, Any]]:
    """Convert a sqlite3.Row to a plain dict."""
    if row is None:
        return None
    return dict(row)


def fetch_exercise(conn: sqlite3.Connection, exercise_id: int) -> Optional[dict]:
    """Load a single exercise by id, parsing JSON fields."""
    row = conn.execute(
        "SELECT * FROM exercises WHERE id = ?", (exercise_id,)
    ).fetchone()
    if not row:
        return None
    ex = dict(row)
    ex["expected_result"] = json.loads(ex["expected_result"] or "{}")
    ex["test_config"] = json.loads(ex["test_config"] or "{}")
    return ex


def fetch_exercises(
    conn: sqlite3.Connection,
    exercise_type: Optional[str] = None,
    difficulties: Optional[list[str]] = None,
) -> list[dict]:
    """List exercises with optional type and difficulty filters."""
    query = "SELECT * FROM exercises WHERE 1=1"
    params: list[Any] = []

    if exercise_type:
        query += " AND exercise_type = ?"
        params.append(exercise_type)

    if difficulties:
        placeholders = ",".join("?" * len(difficulties))
        query += f" AND difficulty IN ({placeholders})"
        params.extend(difficulties)

    query += " ORDER BY sort_order ASC, id ASC"
    rows = conn.execute(query, params).fetchall()
    results = []
    for row in rows:
        ex = dict(row)
        ex["expected_result"] = json.loads(ex["expected_result"] or "{}")
        ex["test_config"] = json.loads(ex["test_config"] or "{}")
        results.append(ex)
    return results
