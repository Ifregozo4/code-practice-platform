"""
Leaderboard: rank users by completed exercises and total points.
"""

from __future__ import annotations

import sqlite3
from typing import Any, Optional


def get_leaderboard(
    conn: sqlite3.Connection,
    limit: int = 20,
) -> list[dict[str, Any]]:
    """
    Return top users ordered by total points (desc), then completed count (desc).

    Users with zero completions still appear if they have registered (optional).
    We include anyone with at least one attempt or completion for a livelier board;
    pure registered-but-idle users are omitted.
    """
    rows = conn.execute(
        """
        SELECT
            u.id AS user_id,
            u.username,
            COUNT(CASE WHEN up.completed = 1 THEN 1 END) AS completed_count,
            COALESCE(SUM(CASE WHEN up.completed = 1 THEN e.points ELSE 0 END), 0) AS total_points,
            COALESCE(SUM(up.attempts), 0) AS total_attempts
        FROM users u
        LEFT JOIN user_progress up ON up.user_id = u.id
        LEFT JOIN exercises e ON e.id = up.exercise_id
        GROUP BY u.id, u.username
        HAVING completed_count > 0 OR total_attempts > 0
        ORDER BY total_points DESC, completed_count DESC, u.username ASC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()

    board = []
    for rank, row in enumerate(rows, start=1):
        board.append(
            {
                "rank": rank,
                "user_id": int(row["user_id"]),
                "username": row["username"],
                "completed_count": int(row["completed_count"]),
                "total_points": int(row["total_points"]),
                "total_attempts": int(row["total_attempts"]),
            }
        )
    return board


def get_user_rank(
    conn: sqlite3.Connection,
    user_id: int,
) -> Optional[dict[str, Any]]:
    """
    Compute the current user's rank among all users with activity.
    Returns None if the user has no scored activity.
    """
    # Full ordered list (no limit) for rank lookup — fine for small practice DBs
    rows = conn.execute(
        """
        SELECT
            u.id AS user_id,
            u.username,
            COUNT(CASE WHEN up.completed = 1 THEN 1 END) AS completed_count,
            COALESCE(SUM(CASE WHEN up.completed = 1 THEN e.points ELSE 0 END), 0) AS total_points
        FROM users u
        LEFT JOIN user_progress up ON up.user_id = u.id
        LEFT JOIN exercises e ON e.id = up.exercise_id
        GROUP BY u.id, u.username
        ORDER BY total_points DESC, completed_count DESC, u.username ASC
        """
    ).fetchall()

    for rank, row in enumerate(rows, start=1):
        if int(row["user_id"]) == int(user_id):
            return {
                "rank": rank,
                "user_id": int(row["user_id"]),
                "username": row["username"],
                "completed_count": int(row["completed_count"]),
                "total_points": int(row["total_points"]),
                "total_users": len(rows),
            }
    return None
