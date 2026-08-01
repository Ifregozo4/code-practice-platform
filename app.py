"""
Code Practice Platform — Streamlit entry point.

Run with:
    streamlit run app.py

No login required: the browser is remembered via a cookie so progress persists.
"""

from __future__ import annotations

import streamlit as st

from auth.auth import get_or_create_browser_user, update_display_name
from database.db import init_db
from ui.styles import inject_styles
from ui.pages_dashboard import render_dashboard
from ui.pages_sql import render_sql_practice
from ui.pages_python import render_python_practice
from ui.pages_leaderboard import render_leaderboard

# ---------------------------------------------------------------------------
# Page config (must be first Streamlit call)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Code Practice Platform",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
)


def get_db():
    """Initialize DB once per session and reuse the connection."""
    if "db_conn" not in st.session_state:
        st.session_state["db_conn"] = init_db()
    return st.session_state["db_conn"]


def ensure_session_defaults() -> None:
    """Set default session keys."""
    if "page" not in st.session_state:
        st.session_state["page"] = "Dashboard"


def render_sidebar(conn, user: dict) -> str:
    """Sidebar navigation. Returns selected page name."""
    st.sidebar.markdown("## 💻 Code Practice")
    st.sidebar.caption("Progress is saved in this browser automatically.")

    # Optional display name for the leaderboard
    with st.sidebar.expander("Your display name", expanded=False):
        new_name = st.text_input(
            "Name on leaderboard",
            value=user["username"],
            max_chars=24,
            key="display_name_input",
            help="2–24 characters. No sign-in required.",
        )
        if st.button("Save name", use_container_width=True, key="save_display_name"):
            ok, msg, updated = update_display_name(conn, user["id"], new_name)
            if ok and updated:
                st.session_state["user"] = updated
                st.sidebar.success(msg)
                st.rerun()
            else:
                st.sidebar.error(msg)

    st.sidebar.markdown(f"**{user['username']}**")
    st.sidebar.markdown("---")

    pages = [
        "Dashboard",
        "SQL Practice",
        "Python Practice",
        "Leaderboard",
    ]
    default_index = 0
    if st.session_state.get("page") in pages:
        default_index = pages.index(st.session_state["page"])

    choice = st.sidebar.radio(
        "Navigate",
        pages,
        index=default_index,
        label_visibility="collapsed",
    )
    st.session_state["page"] = choice

    st.sidebar.markdown("---")
    st.sidebar.caption(
        "Points: Beginner **10** · Intermediate **20** · Advanced **30**"
    )
    return choice


def main() -> None:
    inject_styles()
    ensure_session_defaults()
    conn = get_db()

    # Auto identity from browser cookie — no login wall
    user = get_or_create_browser_user(conn)

    page = render_sidebar(conn, user)

    if page == "Dashboard":
        render_dashboard(conn, user)
    elif page == "SQL Practice":
        render_sql_practice(conn, user)
    elif page == "Python Practice":
        render_python_practice(conn, user)
    elif page == "Leaderboard":
        render_leaderboard(conn, user)
    else:
        render_dashboard(conn, user)


if __name__ == "__main__":
    main()
