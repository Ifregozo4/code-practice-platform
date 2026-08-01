"""
Progress tracking: attempts, completions, points, and dashboard stats.
"""

from __future__ import annotations

import sqlite3
from typing import Any, Optional


def record_attempt(
    conn: sqlite3.Connection,
    user_id: int,
    exercise_id: int,
    success: bool,
) -> dict[str, Any]:
    """
    Record a run attempt. On first successful completion, mark completed
    and award points (points live on the exercise; not duplicated per attempt).

    Returns info: {completed_now, already_completed, attempts, points_awarded}
    """
    row = conn.execute(
        """
        SELECT id, completed, attempts
        FROM user_progress
        WHERE user_id = ? AND exercise_id = ?
        """,
        (user_id, exercise_id),
    ).fetchone()

    points_row = conn.execute(
        "SELECT points FROM exercises WHERE id = ?", (exercise_id,)
    ).fetchone()
    exercise_points = int(points_row["points"]) if points_row else 0

    if row is None:
        completed = 1 if success else 0
        completed_at = "datetime('now')" if success else "NULL"
        # Use parameterized completed_at carefully
        if success:
            conn.execute(
                """
                INSERT INTO user_progress (user_id, exercise_id, completed, attempts, completed_at)
                VALUES (?, ?, 1, 1, datetime('now'))
                """,
                (user_id, exercise_id),
            )
        else:
            conn.execute(
                """
                INSERT INTO user_progress (user_id, exercise_id, completed, attempts, completed_at)
                VALUES (?, ?, 0, 1, NULL)
                """,
                (user_id, exercise_id),
            )
        conn.commit()
        return {
            "completed_now": bool(success),
            "already_completed": False,
            "attempts": 1,
            "points_awarded": exercise_points if success else 0,
        }

    already = bool(row["completed"])
    new_attempts = int(row["attempts"]) + 1

    if success and not already:
        conn.execute(
            """
            UPDATE user_progress
            SET attempts = ?, completed = 1, completed_at = datetime('now')
            WHERE user_id = ? AND exercise_id = ?
            """,
            (new_attempts, user_id, exercise_id),
        )
        conn.commit()
        return {
            "completed_now": True,
            "already_completed": False,
            "attempts": new_attempts,
            "points_awarded": exercise_points,
        }

    conn.execute(
        """
        UPDATE user_progress
        SET attempts = ?
        WHERE user_id = ? AND exercise_id = ?
        """,
        (new_attempts, user_id, exercise_id),
    )
    conn.commit()
    return {
        "completed_now": False,
        "already_completed": already,
        "attempts": new_attempts,
        "points_awarded": 0,
    }


def get_user_progress_map(
    conn: sqlite3.Connection,
    user_id: int,
) -> dict[int, dict[str, Any]]:
    """Map exercise_id -> progress row for a user."""
    rows = conn.execute(
        """
        SELECT exercise_id, completed, attempts, completed_at
        FROM user_progress
        WHERE user_id = ?
        """,
        (user_id,),
    ).fetchall()
    return {
        int(r["exercise_id"]): {
            "completed": bool(r["completed"]),
            "attempts": int(r["attempts"]),
            "completed_at": r["completed_at"],
        }
        for r in rows
    }


def get_dashboard_stats(
    conn: sqlite3.Connection,
    user_id: int,
) -> dict[str, Any]:
    """Aggregate stats for the personal progress dashboard."""
    total_exercises = conn.execute("SELECT COUNT(*) AS c FROM exercises").fetchone()["c"]

    completed_row = conn.execute(
        """
        SELECT COUNT(*) AS c
        FROM user_progress
        WHERE user_id = ? AND completed = 1
        """,
        (user_id,),
    ).fetchone()
    completed_count = int(completed_row["c"])

    points_row = conn.execute(
        """
        SELECT COALESCE(SUM(e.points), 0) AS pts
        FROM user_progress up
        JOIN exercises e ON e.id = up.exercise_id
        WHERE up.user_id = ? AND up.completed = 1
        """,
        (user_id,),
    ).fetchone()
    total_points = int(points_row["pts"])

    attempts_row = conn.execute(
        """
        SELECT COALESCE(SUM(attempts), 0) AS a
        FROM user_progress
        WHERE user_id = ?
        """,
        (user_id,),
    ).fetchone()
    total_attempts = int(attempts_row["a"])

    # Breakdown by type
    by_type = {}
    for etype in ("sql", "python"):
        total_t = conn.execute(
            "SELECT COUNT(*) AS c FROM exercises WHERE exercise_type = ?",
            (etype,),
        ).fetchone()["c"]
        done_t = conn.execute(
            """
            SELECT COUNT(*) AS c
            FROM user_progress up
            JOIN exercises e ON e.id = up.exercise_id
            WHERE up.user_id = ? AND up.completed = 1 AND e.exercise_type = ?
            """,
            (user_id, etype),
        ).fetchone()["c"]
        by_type[etype] = {"completed": int(done_t), "total": int(total_t)}

    # Breakdown by difficulty
    by_difficulty = {}
    for diff in ("Beginner", "Intermediate", "Advanced"):
        total_d = conn.execute(
            "SELECT COUNT(*) AS c FROM exercises WHERE difficulty = ?",
            (diff,),
        ).fetchone()["c"]
        done_d = conn.execute(
            """
            SELECT COUNT(*) AS c
            FROM user_progress up
            JOIN exercises e ON e.id = up.exercise_id
            WHERE up.user_id = ? AND up.completed = 1 AND e.difficulty = ?
            """,
            (user_id, diff),
        ).fetchone()["c"]
        by_difficulty[diff] = {"completed": int(done_d), "total": int(total_d)}

    # Recent completions
    recent = conn.execute(
        """
        SELECT e.title, e.exercise_type, e.difficulty, e.points, up.completed_at
        FROM user_progress up
        JOIN exercises e ON e.id = up.exercise_id
        WHERE up.user_id = ? AND up.completed = 1
        ORDER BY up.completed_at DESC
        LIMIT 10
        """,
        (user_id,),
    ).fetchall()

    return {
        "total_exercises": int(total_exercises),
        "completed_count": completed_count,
        "total_points": total_points,
        "total_attempts": total_attempts,
        "completion_pct": (
            round(100.0 * completed_count / total_exercises, 1)
            if total_exercises
            else 0.0
        ),
        "by_type": by_type,
        "by_difficulty": by_difficulty,
        "recent": [dict(r) for r in recent],
    }


def is_exercise_completed(
    conn: sqlite3.Connection,
    user_id: int,
    exercise_id: int,
) -> bool:
    """Return True if the user has completed the exercise."""
    row = conn.execute(
        """
        SELECT completed FROM user_progress
        WHERE user_id = ? AND exercise_id = ? AND completed = 1
        """,
        (user_id, exercise_id),
    ).fetchone()
    return row is not None
