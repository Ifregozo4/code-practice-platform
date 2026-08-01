"""SQL practice page."""

from __future__ import annotations

import streamlit as st

from database.db import fetch_exercises
from exercises.sql_exercises import run_sql_exercise
from services.progress import get_user_progress_map, record_attempt
from ui.components import (
    clean_starter_code,
    difficulty_filter_widget,
    exercise_selector,
    render_exercise_header,
    render_feedback,
    render_hint,
)


def render_sql_practice(conn, user: dict) -> None:
    """SQL exercise list + editor + checker."""
    st.markdown('<div class="app-title">🗄️ SQL Practice</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="app-subtitle">Query sample tables: employees, departments, orders</div>',
        unsafe_allow_html=True,
    )

    difficulties = difficulty_filter_widget(key="sql_difficulty_filter")
    if not difficulties:
        st.warning("Select at least one difficulty level to see exercises.")
        return

    exercises = fetch_exercises(conn, exercise_type="sql", difficulties=difficulties)
    progress_map = get_user_progress_map(conn, user["id"])

    # Session key for current exercise code cache
    selected = exercise_selector(exercises, progress_map, key="sql_exercise_select")
    if not selected:
        return

    completed = progress_map.get(selected["id"], {}).get("completed", False)
    st.markdown("---")
    render_exercise_header(selected, completed=completed)

    # Schema reference
    with st.expander("📋 Sample schema & data overview", expanded=False):
        st.markdown(
            """
**departments** — `id`, `name`  
**employees** — `id`, `name`, `department_id`, `salary`, `hire_date`  
**orders** — `id`, `employee_id`, `amount`, `order_date`

Departments: Engineering, Sales, HR, Marketing.  
8 employees with varied salaries; several orders for Sales/Marketing staff.
            """
        )

    render_hint(selected.get("hint", ""))

    # Answer box only — question is above, never inside this editor
    starter = clean_starter_code(selected.get("starter_code", "") or "SELECT ")
    code_key = f"sql_code_{selected['id']}"
    if code_key not in st.session_state:
        st.session_state[code_key] = starter

    st.markdown('<div class="answer-label">Your answer (SQL query)</div>', unsafe_allow_html=True)
    user_sql = st.text_area(
        "Your answer (SQL query)",
        height=180,
        key=code_key,
        label_visibility="collapsed",
        placeholder="Write your SQL query here…",
        help="Write a single SELECT statement. The question is above — not in this box.",
    )

    col_run, col_reset, _ = st.columns([1, 1, 3])
    run_clicked = col_run.button("▶ Run query", type="primary", key="sql_run_btn")
    reset_clicked = col_reset.button("Reset code", key="sql_reset_btn")

    if reset_clicked:
        st.session_state[code_key] = starter
        st.rerun()

    if run_clicked:
        result = run_sql_exercise(user_sql, selected)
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
