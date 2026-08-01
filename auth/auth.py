"""
Browser-remembered identity (no login / password).

Each browser gets a long-lived cookie (`cpp_token`). Progress is tied to that
token so returning visitors keep their scores without signing in.
"""

from __future__ import annotations

import re
import secrets
import sqlite3
import uuid
from typing import Any, Optional

import streamlit as st
import streamlit.components.v1 as components

COOKIE_NAME = "cpp_token"
COOKIE_MAX_AGE = 60 * 60 * 24 * 365  # 1 year
DISPLAY_NAME_RE = re.compile(r"^[A-Za-z0-9_ ]{2,24}$")


def _set_browser_cookie(token: str) -> None:
    """Ask the browser to store the identity token for a year."""
    # Escape for JS string safety (token is hex/uuid only)
    safe = token.replace("\\", "").replace('"', "").replace("'", "")
    components.html(
        f"""
        <script>
        document.cookie = "{COOKIE_NAME}={safe}; path=/; max-age={COOKIE_MAX_AGE}; SameSite=Lax";
        </script>
        """,
        height=0,
        width=0,
    )


def _read_browser_token() -> Optional[str]:
    """Read the identity cookie if present."""
    try:
        cookies = st.context.cookies
        token = cookies.get(COOKIE_NAME)
        if token:
            return str(token).strip() or None
    except Exception:
        pass
    return None


def _new_token() -> str:
    return uuid.uuid4().hex


def _default_display_name() -> str:
    return f"Learner_{secrets.token_hex(3)}"


def get_user_by_token(
    conn: sqlite3.Connection,
    token: str,
) -> Optional[dict[str, Any]]:
    row = conn.execute(
        "SELECT id, username, browser_token FROM users WHERE browser_token = ?",
        (token,),
    ).fetchone()
    if not row:
        return None
    return {
        "id": int(row["id"]),
        "username": row["username"],
        "browser_token": row["browser_token"],
    }


def create_browser_user(
    conn: sqlite3.Connection,
    token: Optional[str] = None,
    display_name: Optional[str] = None,
) -> dict[str, Any]:
    """Create a new user row for this browser."""
    token = token or _new_token()
    username = (display_name or _default_display_name()).strip()

    # Ensure unique username (append short suffix on collision)
    base = username
    for _ in range(20):
        existing = conn.execute(
            "SELECT id FROM users WHERE username = ? COLLATE NOCASE",
            (username,),
        ).fetchone()
        if not existing:
            break
        username = f"{base}_{secrets.token_hex(2)}"

    conn.execute(
        """
        INSERT INTO users (username, password_hash, browser_token)
        VALUES (?, '', ?)
        """,
        (username, token),
    )
    conn.commit()
    row = conn.execute(
        "SELECT id, username, browser_token FROM users WHERE browser_token = ?",
        (token,),
    ).fetchone()
    return {
        "id": int(row["id"]),
        "username": row["username"],
        "browser_token": row["browser_token"],
    }


def get_or_create_browser_user(conn: sqlite3.Connection) -> dict[str, Any]:
    """
    Resolve the current browser user.

    Priority:
    1. Session cache
    2. Cookie token → existing DB user
    3. New token + new user + set cookie
    """
    # 1) Already resolved this session
    cached = st.session_state.get("user")
    if cached and cached.get("id") and cached.get("browser_token"):
        # Keep cookie fresh
        _set_browser_cookie(cached["browser_token"])
        return cached

    # 2) Cookie from a previous visit
    token = _read_browser_token()
    if token:
        user = get_user_by_token(conn, token)
        if user:
            st.session_state["user"] = user
            _set_browser_cookie(token)
            return user
        # Cookie points at a deleted user — recreate with same token
        user = create_browser_user(conn, token=token)
        st.session_state["user"] = user
        _set_browser_cookie(token)
        return user

    # 3) First visit — mint identity
    token = _new_token()
    user = create_browser_user(conn, token=token)
    st.session_state["user"] = user
    _set_browser_cookie(token)
    return user


def update_display_name(
    conn: sqlite3.Connection,
    user_id: int,
    new_name: str,
) -> tuple[bool, str, Optional[dict[str, Any]]]:
    """Change the leaderboard display name (optional)."""
    name = (new_name or "").strip()
    if not DISPLAY_NAME_RE.match(name):
        return (
            False,
            "Name must be 2–24 characters: letters, numbers, spaces, underscores.",
            None,
        )

    taken = conn.execute(
        "SELECT id FROM users WHERE username = ? COLLATE NOCASE AND id != ?",
        (name, user_id),
    ).fetchone()
    if taken:
        return False, "That name is already taken. Try another.", None

    conn.execute(
        "UPDATE users SET username = ? WHERE id = ?",
        (name, user_id),
    )
    conn.commit()
    row = conn.execute(
        "SELECT id, username, browser_token FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    user = {
        "id": int(row["id"]),
        "username": row["username"],
        "browser_token": row["browser_token"],
    }
    return True, "Display name updated.", user
