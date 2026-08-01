"""Personal progress dashboard."""

from __future__ import annotations

import streamlit as st

from services.progress import get_dashboard_stats
from services.leaderboard import get_user_rank
from ui.components import render_stat_cards


def render_dashboard(conn, user: dict) -> None:
    """Show the logged-in user's progress overview."""
    st.markdown(
        f'<div class="app-title">Welcome, {user["username"]}! 👋</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="app-subtitle">Your progress is saved automatically in this browser '
        "(no sign-in needed).</div>",
        unsafe_allow_html=True,
    )

    stats = get_dashboard_stats(conn, user["id"])
    rank_info = get_user_rank(conn, user["id"])

    render_stat_cards(
        [
            (str(stats["completed_count"]), "Completed"),
            (f'{stats["completion_pct"]}%', "Progress"),
            (str(stats["total_points"]), "Points"),
            (
                f'#{rank_info["rank"]}' if rank_info and stats["completed_count"] else "—",
                "Rank",
            ),
        ]
    )

    st.markdown("")
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("By topic")
        for etype, data in stats["by_type"].items():
            label = "SQL" if etype == "sql" else "Python"
            total = data["total"] or 1
            pct = data["completed"] / total
            st.markdown(f"**{label}** — {data['completed']} / {data['total']}")
            st.progress(pct)

    with col2:
        st.subheader("By difficulty")
        for diff, data in stats["by_difficulty"].items():
            total = data["total"] or 1
            pct = data["completed"] / total
            st.markdown(f"**{diff}** — {data['completed']} / {data['total']}")
            st.progress(pct)

    st.markdown("---")
    st.subheader("Recent completions")
    recent = stats["recent"]
    if not recent:
        st.info(
            "You haven't completed any exercises yet. "
            "Head to **SQL Practice** or **Python Practice** to get started!"
        )
    else:
        for item in recent:
            type_label = "SQL" if item["exercise_type"] == "sql" else "Python"
            when = item["completed_at"] or ""
            st.markdown(
                f"- **{item['title']}** · {type_label} · {item['difficulty']} · "
                f"+{item['points']} pts · _{when}_"
            )

    st.markdown("---")
    st.caption(
        f"Total attempts recorded: **{stats['total_attempts']}** · "
        f"Exercises available: **{stats['total_exercises']}**"
    )
