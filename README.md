# Code Practice Platform

Interactive web app for practicing **SQL** and **Python** fundamentals.  
Built with **Python**, **Streamlit**, and **SQLite**.

## Features

- **No sign-in** — your browser is remembered via a cookie; progress stays on this machine
- **Optional display name** — change how you appear on the leaderboard (sidebar)
- **SQL practice** — SELECT, WHERE, ORDER BY, JOINs, GROUP BY, subqueries on sample tables
- **Python practice** — variables, conditionals, loops, functions, lists, dictionaries, algorithms
- **Automatic checking** — Run button compares your solution to expected results
- **Hints** — expand for guidance when stuck
- **Difficulty filter** — Beginner (10 pts) · Intermediate (20 pts) · Advanced (30 pts)
- **Progress dashboard** — completions, points, breakdown by topic & difficulty
- **Leaderboard** — top learners by points and completed exercises

## Quick start

```bash
cd code-practice-platform
pip install -r requirements.txt
streamlit run app.py
```

Then open the URL Streamlit prints (usually http://localhost:8501).

## Project layout

```
code-practice-platform/
├── app.py                 # Entry point — navigation & session
├── requirements.txt
├── README.md
├── database/
│   └── db.py              # SQLite schema, seed, queries
├── auth/
│   └── auth.py            # Browser cookie identity (no login)
├── exercises/
│   ├── sql_exercises.py   # SQL catalog + checker
│   └── python_exercises.py# Python catalog + sandbox checker
├── services/
│   ├── progress.py        # Attempts, completions, dashboard stats
│   └── leaderboard.py     # Rankings
├── ui/
│   ├── styles.py          # CSS + badges
│   ├── components.py      # Shared widgets
│   ├── pages_auth.py
│   ├── pages_dashboard.py
│   ├── pages_sql.py
│   ├── pages_python.py
│   └── pages_leaderboard.py
└── data/
    └── practice.db        # Created automatically on first run
```

## How exercises work

### SQL
Your query runs on an **ephemeral in-memory** SQLite database with sample  
`employees`, `departments`, and `orders` tables. Only single `SELECT`  
statements are allowed (no writes to the app database).

### Python
Code runs in a **restricted sandbox** (limited builtins). Exercises check  
either printed output or a function against multiple test cases.

## Extending

Add a new exercise by appending a dict to `SQL_EXERCISE_DEFS` or  
`PYTHON_EXERCISE_DEFS` in the corresponding file under `exercises/`.  
On the next app start, `seed_exercises()` inserts or updates by `slug`.

## Security notes

This is a **local learning tool**, not a hardened multi-tenant product:

- Identity is a browser cookie (`cpp_token`), not a password account
- User SQL never touches the main app database
- Python sandbox blocks common dangerous patterns; it is not a full security jail

## License

MIT — use freely for learning and teaching.
