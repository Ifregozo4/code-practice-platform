"""Shared Streamlit UI components."""

from __future__ import annotations

from typing import Any, Optional

import streamlit as st

from ui.styles import difficulty_badge, done_badge, points_badge, type_badge


def render_stat_cards(stats: list[tuple[str, str]]) -> None:
    """
    Render a row of stat cards.
    stats: list of (value, label)
    """
    cols = st.columns(len(stats))
    for col, (value, label) in zip(cols, stats):
        with col:
            st.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-value">{value}</div>
                    <div class="stat-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_exercise_header(exercise: dict, completed: bool = False) -> None:
    """
    Title, badges, and the exercise question in a panel *outside* the answer editor.

    The question lives only here so it never mixes with the user's code/query box.
    """
    badges = (
        type_badge(exercise["exercise_type"])
        + difficulty_badge(exercise["difficulty"])
        + points_badge(exercise["points"])
        + (done_badge() if completed else "")
    )
    st.markdown(f"### {exercise['title']}")
    st.markdown(badges, unsafe_allow_html=True)

    # Dedicated question panel (not inside the editor)
    description = (exercise.get("description") or "").strip()
    st.markdown(
        f"""
        <div class="question-panel">
            <div class="question-panel-label">Question</div>
            <div class="question-panel-body">{_md_to_safe_html(description)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _md_to_safe_html(text: str) -> str:
    """
    Lightweight markdown → HTML for the question panel.
    Handles paragraphs, **bold**, `code`, and simple lists.
    """
    import html
    import re

    escaped = html.escape(text)
    # bold
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    # inline code
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    # line breaks: blank line → paragraph break, single newline → <br>
    parts = re.split(r"\n\s*\n", escaped)
    html_parts = []
    for part in parts:
        lines = part.split("\n")
        # bullet-ish lines starting with "- "
        if all(line.strip().startswith("- ") or not line.strip() for line in lines if line.strip()):
            items = []
            for line in lines:
                s = line.strip()
                if s.startswith("- "):
                    items.append(f"<li>{s[2:]}</li>")
            if items:
                html_parts.append("<ul>" + "".join(items) + "</ul>")
                continue
        html_parts.append("<p>" + "<br>".join(lines) + "</p>")
    return "".join(html_parts)


def clean_starter_code(starter: str) -> str:
    """
    Keep only scaffold code for the answer box.

    Drops instructional comment lines so the question never lives inside the editor.
    """
    if not starter:
        return ""
    cleaned_lines = []
    for line in starter.splitlines():
        stripped = line.strip()
        # Drop pure instructional comments (keep structural pass / empty scaffolds)
        if stripped.startswith("#") and not stripped.startswith("#!"):
            # Keep only very short structural markers like "# ..."
            lower = stripped.lower()
            instructional = any(
                w in lower
                for w in (
                    "return",
                    "print",
                    "write",
                    "implement",
                    "use a",
                    "build",
                    "without",
                    "hello",
                    "even",
                    "odd",
                    "greeting",
                    "largest",
                    "dict",
                    "list",
                    "sum",
                )
            )
            if instructional or len(stripped) > 4:
                continue
        if stripped.startswith("--"):
            continue
        cleaned_lines.append(line.rstrip())
    # Trim leading/trailing blank lines
    while cleaned_lines and not cleaned_lines[0].strip():
        cleaned_lines.pop(0)
    while cleaned_lines and not cleaned_lines[-1].strip():
        cleaned_lines.pop()
    return "\n".join(cleaned_lines) + ("\n" if cleaned_lines else "")


def render_feedback(result: dict[str, Any]) -> None:
    """Show success/error feedback after running an exercise."""
    if result.get("success"):
        st.markdown(
            f'<div class="feedback-success"><strong>✅ Success!</strong><br>'
            f'{_escape(result.get("message", ""))}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="feedback-error"><strong>❌ Not quite.</strong><br>'
            f'<pre style="white-space:pre-wrap;margin:0.4rem 0 0 0;background:transparent;'
            f'color:inherit;font-size:0.9rem;">{_escape(result.get("message", ""))}</pre></div>',
            unsafe_allow_html=True,
        )

    details = result.get("details") or []
    if details:
        with st.expander("Test case details", expanded=not result.get("success")):
            for line in details:
                st.markdown(f"```\n{line}\n```")

    # SQL result table preview
    if result.get("columns") is not None and result.get("rows") is not None:
        cols = result["columns"]
        rows = result["rows"]
        if cols:
            with st.expander("Your query result", expanded=True):
                try:
                    import pandas as pd

                    df = pd.DataFrame(rows, columns=cols)
                    st.dataframe(df, use_container_width=True, hide_index=True)
                except Exception:
                    # Fallback without pandas
                    st.table(
                        [dict(zip(cols, row)) for row in rows]
                        if rows
                        else [{c: "" for c in cols}]
                    )


def render_hint(hint: str) -> None:
    """Collapsible hint section."""
    if not hint:
        return
    with st.expander("💡 Need a hint?"):
        st.markdown(hint)


def difficulty_filter_widget(
    key: str = "difficulty_filter",
    default: Optional[list[str]] = None,
) -> list[str]:
    """Multiselect for difficulty levels. Returns selected list."""
    options = ["Beginner", "Intermediate", "Advanced"]
    if default is None:
        default = options
    selected = st.multiselect(
        "Filter by difficulty",
        options=options,
        default=default,
        key=key,
        help="Show only exercises at the selected difficulty levels.",
    )
    return selected


def exercise_selector(
    exercises: list[dict],
    progress_map: dict[int, dict],
    key: str,
) -> Optional[dict]:
    """
    Radio/select list of exercises with completion markers.
    Returns the selected exercise dict, or None if empty.
    """
    if not exercises:
        st.info("No exercises match your filters. Try selecting more difficulty levels.")
        return None

    labels = []
    for ex in exercises:
        done = progress_map.get(ex["id"], {}).get("completed", False)
        mark = "✅" if done else "⬜"
        labels.append(
            f"{mark} [{ex['difficulty']}] {ex['title']} ({ex['points']} pts)"
        )

    choice = st.radio(
        "Choose an exercise",
        options=range(len(exercises)),
        format_func=lambda i: labels[i],
        key=key,
    )
    return exercises[choice]


def _escape(text: str) -> str:
    """Minimal HTML escape for feedback messages."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
