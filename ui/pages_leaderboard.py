"""Leaderboard page."""

from __future__ import annotations

import streamlit as st

from services.leaderboard import get_leaderboard, get_user_rank
from ui.components import render_stat_cards


def render_leaderboard(conn, user: dict) -> None:
    """Show top users by points and completions."""
    st.markdown('<div class="app-title">🏆 Leaderboard</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="app-subtitle">Top learners by points earned and exercises completed</div>',
        unsafe_allow_html=True,
    )

    board = get_leaderboard(conn, limit=20)
    me = get_user_rank(conn, user["id"])

    if me:
        render_stat_cards(
            [
                (f'#{me["rank"]}', "Your rank"),
                (str(me["total_points"]), "Your points"),
                (str(me["completed_count"]), "Completed"),
                (str(me["total_users"]), "Active users"),
            ]
        )
    else:
        st.info("Complete or attempt an exercise to appear on the leaderboard!")

    st.markdown("---")

    if not board:
        st.warning("No one is on the leaderboard yet. Be the first to complete an exercise!")
        return

    # Build display table
    rows = []
    for entry in board:
        is_you = entry["user_id"] == user["id"]
        medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(entry["rank"], "")
        rows.append(
            {
                "Rank": f'{medal} {entry["rank"]}'.strip(),
                "User": f'{entry["username"]}{"  ← you" if is_you else ""}',
                "Completed": entry["completed_count"],
                "Points": entry["total_points"],
                "Attempts": entry["total_attempts"],
            }
        )

    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Rank": st.column_config.TextColumn("Rank", width="small"),
            "User": st.column_config.TextColumn("User", width="medium"),
            "Completed": st.column_config.NumberColumn("Completed", width="small"),
            "Points": st.column_config.NumberColumn("Points", width="small"),
            "Attempts": st.column_config.NumberColumn("Attempts", width="small"),
        },
    )

    st.caption(
        "Ranking: higher **points** first, then more **completed** exercises. "
        "Points: Beginner = 10 · Intermediate = 20 · Advanced = 30."
    )
