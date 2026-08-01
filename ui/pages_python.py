"""Python practice page."""

from __future__ import annotations

import streamlit as st

from database.db import fetch_exercises
from exercises.python_exercises import run_python_exercise
from services.progress import get_user_progress_map, record_attempt
from ui.components import (
    clean_starter_code,
    difficulty_filter_widget,
    exercise_selector,
    render_exercise_header,
    render_feedback,
    render_hint,
)


def render_python_practice(conn, user: dict) -> None:
    """Python exercise list + editor + checker."""
    st.markdown('<div class="app-title">🐍 Python Practice</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="app-subtitle">Variables, loops, functions, lists, dicts &amp; algorithms</div>',
        unsafe_allow_html=True,
    )

    difficulties = difficulty_filter_widget(key="py_difficulty_filter")
    if not difficulties:
        st.warning("Select at least one difficulty level to see exercises.")
        return

    exercises = fetch_exercises(conn, exercise_type="python", difficulties=difficulties)
    progress_map = get_user_progress_map(conn, user["id"])

    selected = exercise_selector(exercises, progress_map, key="py_exercise_select")
    if not selected:
        return

    completed = progress_map.get(selected["id"], {}).get("completed", False)
    st.markdown("---")
    render_exercise_header(selected, completed=completed)
    render_hint(selected.get("hint", ""))

    # Answer box only — question is above, never inside this editor
    starter = clean_starter_code(selected.get("starter_code", "") or "")
    code_key = f"py_code_{selected['id']}"
    if code_key not in st.session_state:
        st.session_state[code_key] = starter

    st.markdown('<div class="answer-label">Your answer (Python code)</div>', unsafe_allow_html=True)
    user_code = st.text_area(
        "Your answer (Python code)",
        height=220,
        key=code_key,
        label_visibility="collapsed",
        placeholder="Write your Python solution here…",
        help="Write your solution here. The question is above — not in this box.",
    )

    col_run, col_reset, _ = st.columns([1, 1, 3])
    run_clicked = col_run.button("▶ Run code", type="primary", key="py_run_btn")
    reset_clicked = col_reset.button("Reset code", key="py_reset_btn")

    if reset_clicked:
        st.session_state[code_key] = starter
        st.rerun()

    if run_clicked:
        result = run_python_exercise(user_code, selected)
        prog = record_attempt(conn, user["id"], selected["id"], success=result["success"])

        render_feedback(result)

        if result["success"]:
            if prog["completed_now"]:
                st.balloons()
                st.success(
                    f"🎉 Exercise completed! You earned **{prog['points_awarded']}** points."
                )
            elif prog["already_completed"]:
                st.info("You already completed this exercise earlier. Great review!")
        else:
            st.caption(f"Attempts on this exercise: {prog['attempts']}")
