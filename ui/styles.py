"""Custom CSS for a clean, beginner-friendly Streamlit UI."""

CUSTOM_CSS = """
<style>
    /* ----- Global ----- */
    .main .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1100px;
    }

    /* ----- Hero / headers ----- */
    .app-title {
        font-size: 1.85rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 0.15rem;
    }
    .app-subtitle {
        color: #64748b;
        font-size: 1rem;
        margin-bottom: 1.25rem;
    }

    /* ----- Cards ----- */
    .stat-card {
        background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1rem 1.15rem;
        text-align: center;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
    }
    .stat-card .stat-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #4f46e5;
        line-height: 1.2;
    }
    .stat-card .stat-label {
        font-size: 0.85rem;
        color: #64748b;
        margin-top: 0.25rem;
    }

    .exercise-card {
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1rem 1.15rem;
        margin-bottom: 0.75rem;
        background: #ffffff;
    }
    .exercise-card.completed {
        border-color: #86efac;
        background: #f0fdf4;
    }

    /* ----- Badges ----- */
    .badge {
        display: inline-block;
        padding: 0.15rem 0.55rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 0.35rem;
    }
    .badge-beginner {
        background: #dcfce7;
        color: #166534;
    }
    .badge-intermediate {
        background: #fef3c7;
        color: #92400e;
    }
    .badge-advanced {
        background: #fee2e2;
        color: #991b1b;
    }
    .badge-points {
        background: #e0e7ff;
        color: #3730a3;
    }
    .badge-done {
        background: #bbf7d0;
        color: #14532d;
    }
    .badge-sql {
        background: #dbeafe;
        color: #1e40af;
    }
    .badge-python {
        background: #f3e8ff;
        color: #6b21a8;
    }

    /* ----- Feedback boxes ----- */
    .feedback-success {
        background: #ecfdf5;
        border-left: 4px solid #10b981;
        padding: 0.85rem 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.75rem 0;
        color: #065f46;
    }
    .feedback-error {
        background: #fef2f2;
        border-left: 4px solid #ef4444;
        padding: 0.85rem 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.75rem 0;
        color: #991b1b;
    }
    .feedback-info {
        background: #eff6ff;
        border-left: 4px solid #3b82f6;
        padding: 0.85rem 1rem;
        border-radius: 0 8px 8px 0;
        margin: 0.75rem 0;
        color: #1e40af;
    }

    /* ----- Leaderboard highlight ----- */
    .you-row {
        background: #eef2ff !important;
        font-weight: 600;
    }

    /* ----- Sidebar polish ----- */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }
    section[data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    section[data-testid="stSidebar"] .stRadio label {
        padding: 0.35rem 0;
    }

    /* Soften code editor areas */
    .stTextArea textarea {
        font-family: "Cascadia Code", "Fira Code", Consolas, monospace !important;
        font-size: 0.9rem !important;
    }

    /* Question panel — outside the answer editor */
    .question-panel {
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        border-left: 5px solid #4f46e5;
        border-radius: 10px;
        padding: 1rem 1.15rem 1.05rem 1.15rem;
        margin: 0.75rem 0 1.1rem 0;
    }
    .question-panel-label {
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #4f46e5;
        margin-bottom: 0.45rem;
    }
    .question-panel-body {
        color: #1e293b;
        font-size: 0.98rem;
        line-height: 1.55;
    }
    .question-panel-body p {
        margin: 0 0 0.55rem 0;
    }
    .question-panel-body p:last-child {
        margin-bottom: 0;
    }
    .question-panel-body ul {
        margin: 0.35rem 0 0.55rem 1.1rem;
        padding: 0;
    }
    .question-panel-body code {
        background: #e2e8f0;
        padding: 0.1rem 0.35rem;
        border-radius: 4px;
        font-size: 0.9em;
    }
    .answer-label {
        font-size: 0.95rem;
        font-weight: 600;
        color: #334155;
        margin: 0.25rem 0 0.35rem 0;
    }
</style>
"""


def inject_styles() -> None:
    """Apply custom CSS to the current Streamlit page."""
    import streamlit as st

    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def difficulty_badge(difficulty: str) -> str:
    """HTML badge for difficulty level."""
    key = difficulty.lower()
    return f'<span class="badge badge-{key}">{difficulty}</span>'


def points_badge(points: int) -> str:
    return f'<span class="badge badge-points">{points} pts</span>'


def type_badge(exercise_type: str) -> str:
    label = exercise_type.upper() if exercise_type == "sql" else "Python"
    return f'<span class="badge badge-{exercise_type}">{label}</span>'


def done_badge() -> str:
    return '<span class="badge badge-done">✓ Completed</span>'
