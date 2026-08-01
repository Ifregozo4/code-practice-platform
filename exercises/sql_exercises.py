"""
SQL exercise definitions and automatic checker.

Each exercise runs against an ephemeral in-memory SQLite database built from
test_config.setup_sql so the main app database is never exposed to user queries.
"""

from __future__ import annotations

import re
import sqlite3
from typing import Any

# ---------------------------------------------------------------------------
# Shared practice schema used by most SQL exercises
# ---------------------------------------------------------------------------

COMMON_SETUP = """
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER,
    salary REAL NOT NULL,
    hire_date TEXT,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    employee_id INTEGER,
    amount REAL NOT NULL,
    order_date TEXT,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);

INSERT INTO departments (id, name) VALUES
    (1, 'Engineering'),
    (2, 'Sales'),
    (3, 'HR'),
    (4, 'Marketing');

INSERT INTO employees (id, name, department_id, salary, hire_date) VALUES
    (1, 'Alice', 1, 95000, '2020-01-15'),
    (2, 'Bob', 1, 87000, '2019-06-01'),
    (3, 'Carol', 2, 72000, '2021-03-20'),
    (4, 'Dave', 2, 68000, '2022-07-10'),
    (5, 'Eve', 3, 61000, '2018-11-05'),
    (6, 'Frank', 1, 105000, '2017-02-28'),
    (7, 'Grace', 4, 78000, '2020-09-12'),
    (8, 'Hank', 4, 55000, '2023-01-08');

INSERT INTO orders (id, employee_id, amount, order_date) VALUES
    (1, 3, 1500.00, '2023-01-10'),
    (2, 3, 2300.50, '2023-02-14'),
    (3, 4, 890.00, '2023-01-22'),
    (4, 1, 500.00, '2023-03-01'),
    (5, 7, 1200.00, '2023-02-28'),
    (6, 4, 3100.00, '2023-03-15'),
    (7, 3, 750.25, '2023-03-20');
"""

# ---------------------------------------------------------------------------
# Exercise catalog (25 SQL exercises — ~3x original set)
# ---------------------------------------------------------------------------

SQL_EXERCISE_DEFS: list[dict[str, Any]] = [
    {
        "slug": "sql-select-all-employees",
        "title": "Select All Employees",
        "description": (
            "Write a SQL query that returns **all columns** from the `employees` table.\n\n"
            "**Available tables:** `employees`, `departments`, `orders`\n\n"
            "Tip: use `SELECT *` when you need every column."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "-- Return every row and column from employees\nSELECT ",
        "hint": "Try: `SELECT * FROM employees;`",
        "expected_result": {
            "columns": ["id", "name", "department_id", "salary", "hire_date"],
            "rows": [
                [1, "Alice", 1, 95000.0, "2020-01-15"],
                [2, "Bob", 1, 87000.0, "2019-06-01"],
                [3, "Carol", 2, 72000.0, "2021-03-20"],
                [4, "Dave", 2, 68000.0, "2022-07-10"],
                [5, "Eve", 3, 61000.0, "2018-11-05"],
                [6, "Frank", 1, 105000.0, "2017-02-28"],
                [7, "Grace", 4, 78000.0, "2020-09-12"],
                [8, "Hank", 4, 55000.0, "2023-01-08"],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 10,
    },
    {
        "slug": "sql-select-employee-names",
        "title": "Select Employee Names",
        "description": (
            "Return only the `name` column for every employee.\n\n"
            "Expected columns: `name`."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "-- Just the names\nSELECT ",
        "hint": "`SELECT name FROM employees;`",
        "expected_result": {
            "columns": ["name"],
            "rows": [["Alice"], ["Bob"], ["Carol"], ["Dave"], ["Eve"], ["Frank"], ["Grace"], ["Hank"]],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 15,
    },
    {
        "slug": "sql-filter-by-department",
        "title": "Filter by Department",
        "description": (
            "Return the `name` and `salary` of all employees who work in "
            "**Engineering** (department_id = 1).\n\n"
            "Columns should be: `name`, `salary`."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "-- Employees in Engineering (department_id = 1)\nSELECT ",
        "hint": "Use `WHERE department_id = 1` and select only `name` and `salary`.",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [["Alice", 95000.0], ["Bob", 87000.0], ["Frank", 105000.0]],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 20,
    },
    {
        "slug": "sql-sales-team",
        "title": "Sales Team Salaries",
        "description": (
            "Return `name` and `salary` for employees in **Sales** (department_id = 2)."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "-- Sales employees\nSELECT ",
        "hint": "`WHERE department_id = 2`",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [["Carol", 72000.0], ["Dave", 68000.0]],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 22,
    },
    {
        "slug": "sql-sort-by-salary",
        "title": "Sort by Salary",
        "description": (
            "Return every employee's `name` and `salary`, sorted by salary from "
            "**highest to lowest** (descending)."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "-- Names and salaries, highest first\nSELECT ",
        "hint": "Use `ORDER BY salary DESC`.",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [
                ["Frank", 105000.0], ["Alice", 95000.0], ["Bob", 87000.0],
                ["Grace", 78000.0], ["Carol", 72000.0], ["Dave", 68000.0],
                ["Eve", 61000.0], ["Hank", 55000.0],
            ],
            "order_matters": True,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 30,
    },
    {
        "slug": "sql-names-alphabetical",
        "title": "Names Alphabetical",
        "description": "Return every employee `name` sorted **A → Z**.",
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "SELECT name FROM employees\nORDER BY ",
        "hint": "`ORDER BY name` (ascending is the default).",
        "expected_result": {
            "columns": ["name"],
            "rows": [["Alice"], ["Bob"], ["Carol"], ["Dave"], ["Eve"], ["Frank"], ["Grace"], ["Hank"]],
            "order_matters": True,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 32,
    },
    {
        "slug": "sql-high-salary-filter",
        "title": "High Salary Filter",
        "description": (
            "Return `name` and `salary` for employees earning **more than 70000**."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "SELECT name, salary\nFROM employees\nWHERE ",
        "hint": "`WHERE salary > 70000`",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [
                ["Alice", 95000.0], ["Bob", 87000.0], ["Carol", 72000.0],
                ["Frank", 105000.0], ["Grace", 78000.0],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 34,
    },
    {
        "slug": "sql-count-employees",
        "title": "Count Employees",
        "description": (
            "Return a single row with the total number of employees as `employee_count`."
        ),
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "SELECT COUNT(*) AS employee_count\nFROM ",
        "hint": "`SELECT COUNT(*) AS employee_count FROM employees`",
        "expected_result": {
            "columns": ["employee_count"],
            "rows": [[8]],
            "order_matters": True,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 36,
    },
    {
        "slug": "sql-hire-date-eve",
        "title": "Find Eve's Hire Date",
        "description": "Return the `hire_date` of the employee named **Eve**.",
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "SELECT hire_date FROM employees\nWHERE ",
        "hint": "`WHERE name = 'Eve'`",
        "expected_result": {
            "columns": ["hire_date"],
            "rows": [["2018-11-05"]],
            "order_matters": True,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 38,
    },
    {
        "slug": "sql-departments-sorted",
        "title": "Departments Sorted",
        "description": "Return department `name`s sorted alphabetically.",
        "exercise_type": "sql",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "SELECT name FROM departments\nORDER BY ",
        "hint": "`ORDER BY name`",
        "expected_result": {
            "columns": ["name"],
            "rows": [["Engineering"], ["HR"], ["Marketing"], ["Sales"]],
            "order_matters": True,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 39,
    },
    {
        "slug": "sql-join-employees-depts",
        "title": "Join Employees & Departments",
        "description": (
            "Return each employee's `name` along with their department `name` "
            "(alias the department name as `department`).\n\n"
            "Use an **INNER JOIN** between `employees` and `departments`.\n\n"
            "Expected columns: `name`, `department`."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": (
            "SELECT e.name, d.name AS department\n"
            "FROM employees e\n"
            "JOIN "
        ),
        "hint": "JOIN departments d ON e.department_id = d.id.",
        "expected_result": {
            "columns": ["name", "department"],
            "rows": [
                ["Alice", "Engineering"], ["Bob", "Engineering"], ["Carol", "Sales"],
                ["Dave", "Sales"], ["Eve", "HR"], ["Frank", "Engineering"],
                ["Grace", "Marketing"], ["Hank", "Marketing"],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 40,
    },
    {
        "slug": "sql-avg-salary-by-dept",
        "title": "Average Salary by Department",
        "description": (
            "For each department, return the department `name` and the "
            "**average salary** of its employees (alias as `avg_salary`).\n\n"
            "Use `GROUP BY`. Expected columns: `name`, `avg_salary`."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": (
            "SELECT d.name, AVG(e.salary) AS avg_salary\n"
            "FROM departments d\n"
            "JOIN employees e ON d.id = e.department_id\n"
            "GROUP BY "
        ),
        "hint": "GROUP BY d.name. Use AVG(e.salary) AS avg_salary.",
        "expected_result": {
            "columns": ["name", "avg_salary"],
            "rows": [
                ["Engineering", 95666.66666666667],
                ["Sales", 70000.0],
                ["HR", 61000.0],
                ["Marketing", 66500.0],
            ],
            "order_matters": False,
            "float_tolerance": 0.01,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 50,
    },
    {
        "slug": "sql-salary-between",
        "title": "Salary Between Range",
        "description": (
            "Return `name` and `salary` for employees earning between "
            "**60000 and 80000** inclusive."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "SELECT name, salary FROM employees\nWHERE ",
        "hint": "`WHERE salary BETWEEN 60000 AND 80000`",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [
                ["Carol", 72000.0], ["Dave", 68000.0],
                ["Eve", 61000.0], ["Grace", 78000.0],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 52,
    },
    {
        "slug": "sql-top-3-salaries",
        "title": "Top 3 Salaries",
        "description": (
            "Return the top **3** employees by salary (highest first). "
            "Columns: `name`, `salary`."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "SELECT name, salary FROM employees\nORDER BY salary DESC\nLIMIT ",
        "hint": "`ORDER BY salary DESC LIMIT 3`",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [["Frank", 105000.0], ["Alice", 95000.0], ["Bob", 87000.0]],
            "order_matters": True,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 54,
    },
    {
        "slug": "sql-hired-since-2020",
        "title": "Hired Since 2020",
        "description": (
            "Return `name` and `hire_date` for employees hired on or after "
            "**2020-01-01**."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "SELECT name, hire_date FROM employees\nWHERE ",
        "hint": "`WHERE hire_date >= '2020-01-01'`",
        "expected_result": {
            "columns": ["name", "hire_date"],
            "rows": [
                ["Alice", "2020-01-15"], ["Carol", "2021-03-20"],
                ["Dave", "2022-07-10"], ["Grace", "2020-09-12"],
                ["Hank", "2023-01-08"],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 56,
    },
    {
        "slug": "sql-headcount-by-dept",
        "title": "Headcount by Department",
        "description": (
            "For each department, return `name` and `headcount` (number of employees). "
            "Include departments even if empty (use LEFT JOIN)."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": (
            "SELECT d.name, COUNT(e.id) AS headcount\n"
            "FROM departments d\n"
            "LEFT JOIN employees e ON d.id = e.department_id\n"
            "GROUP BY "
        ),
        "hint": "LEFT JOIN + COUNT(e.id) + GROUP BY d.name",
        "expected_result": {
            "columns": ["name", "headcount"],
            "rows": [
                ["Engineering", 3], ["HR", 1], ["Marketing", 2], ["Sales", 2],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 58,
    },
    {
        "slug": "sql-sales-join-filter",
        "title": "Sales Staff via JOIN",
        "description": (
            "Using a JOIN (not department_id alone), return `name`, `department`, "
            "and `salary` for employees in the **Sales** department.\n\n"
            "Alias department name as `department`."
        ),
        "exercise_type": "sql",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": (
            "SELECT e.name, d.name AS department, e.salary\n"
            "FROM employees e\n"
            "JOIN departments d ON e.department_id = d.id\n"
            "WHERE "
        ),
        "hint": "`WHERE d.name = 'Sales'`",
        "expected_result": {
            "columns": ["name", "department", "salary"],
            "rows": [
                ["Carol", "Sales", 72000.0],
                ["Dave", "Sales", 68000.0],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 59,
    },
    {
        "slug": "sql-high-earners-subquery",
        "title": "High Earners (Subquery)",
        "description": (
            "Return the `name` and `salary` of employees who earn **more than "
            "the overall average salary**.\n\n"
            "Use a **subquery** to compute the average."
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT name, salary\nFROM employees\nWHERE salary > "
        ),
        "hint": "WHERE salary > (SELECT AVG(salary) FROM employees)",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [
                ["Alice", 95000.0], ["Bob", 87000.0],
                ["Frank", 105000.0], ["Grace", 78000.0],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 60,
    },
    {
        "slug": "sql-orders-total-by-employee",
        "title": "Order Totals by Employee",
        "description": (
            "Return each employee's `name` and **total order amount** "
            "(`total_amount`) for employees who have at least one order."
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT e.name, SUM(o.amount) AS total_amount\n"
            "FROM employees e\n"
            "JOIN orders o ON e.id = o.employee_id\n"
            "GROUP BY "
        ),
        "hint": "GROUP BY e.name. SUM(o.amount) AS total_amount.",
        "expected_result": {
            "columns": ["name", "total_amount"],
            "rows": [
                ["Carol", 4550.75], ["Dave", 3990.0],
                ["Alice", 500.0], ["Grace", 1200.0],
            ],
            "order_matters": False,
            "float_tolerance": 0.01,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 70,
    },
    {
        "slug": "sql-employees-without-orders",
        "title": "Employees Without Orders",
        "description": (
            "Return the `name` of employees who have **no orders** "
            "(use LEFT JOIN and check for NULL)."
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT e.name\n"
            "FROM employees e\n"
            "LEFT JOIN orders o ON e.id = o.employee_id\n"
            "WHERE "
        ),
        "hint": "`WHERE o.id IS NULL`",
        "expected_result": {
            "columns": ["name"],
            "rows": [["Bob"], ["Eve"], ["Frank"], ["Hank"]],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 72,
    },
    {
        "slug": "sql-order-count-per-employee",
        "title": "Order Count per Employee",
        "description": (
            "For **every** employee, return `name` and `order_count` "
            "(0 if they have no orders). Use LEFT JOIN + GROUP BY."
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT e.name, COUNT(o.id) AS order_count\n"
            "FROM employees e\n"
            "LEFT JOIN orders o ON e.id = o.employee_id\n"
            "GROUP BY "
        ),
        "hint": "COUNT(o.id) counts non-NULL order rows after LEFT JOIN.",
        "expected_result": {
            "columns": ["name", "order_count"],
            "rows": [
                ["Alice", 1], ["Bob", 0], ["Carol", 3], ["Dave", 2],
                ["Eve", 0], ["Frank", 0], ["Grace", 1], ["Hank", 0],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 74,
    },
    {
        "slug": "sql-having-high-avg",
        "title": "Departments with High Average",
        "description": (
            "Return department `name` and `avg_salary` only for departments "
            "whose average salary is **greater than 70000**. Use HAVING."
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT d.name, AVG(e.salary) AS avg_salary\n"
            "FROM departments d\n"
            "JOIN employees e ON d.id = e.department_id\n"
            "GROUP BY d.name\n"
            "HAVING "
        ),
        "hint": "`HAVING AVG(e.salary) > 70000`",
        "expected_result": {
            "columns": ["name", "avg_salary"],
            "rows": [["Engineering", 95666.66666666667]],
            "order_matters": False,
            "float_tolerance": 0.01,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 76,
    },
    {
        "slug": "sql-top-seller",
        "title": "Top Seller by Order Total",
        "description": (
            "Return the single employee with the **highest total order amount**: "
            "columns `name`, `total_amount`. (One row, highest first.)"
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT e.name, SUM(o.amount) AS total_amount\n"
            "FROM employees e\n"
            "JOIN orders o ON e.id = o.employee_id\n"
            "GROUP BY e.name\n"
            "ORDER BY total_amount DESC\n"
            "LIMIT "
        ),
        "hint": "GROUP BY + ORDER BY total_amount DESC LIMIT 1",
        "expected_result": {
            "columns": ["name", "total_amount"],
            "rows": [["Carol", 4550.75]],
            "order_matters": True,
            "float_tolerance": 0.01,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 78,
    },
    {
        "slug": "sql-salary-bands",
        "title": "Salary Bands with CASE",
        "description": (
            "Return every employee's `name` and a `band` column using CASE:\n"
            "- salary >= 90000 → `'high'`\n"
            "- salary >= 70000 → `'mid'`\n"
            "- otherwise → `'low'`"
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT name,\n"
            "  CASE\n"
            "    WHEN salary >= 90000 THEN 'high'\n"
            "    WHEN salary >= 70000 THEN 'mid'\n"
            "    ELSE 'low'\n"
            "  END AS band\n"
            "FROM "
        ),
        "hint": "Finish with `FROM employees`. Order of WHEN clauses matters.",
        "expected_result": {
            "columns": ["name", "band"],
            "rows": [
                ["Alice", "high"], ["Bob", "mid"], ["Carol", "mid"],
                ["Dave", "low"], ["Eve", "low"], ["Frank", "high"],
                ["Grace", "mid"], ["Hank", "low"],
            ],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 80,
    },
    {
        "slug": "sql-max-earner",
        "title": "Highest Paid Employee",
        "description": (
            "Return `name` and `salary` of the employee(s) with the "
            "**maximum** salary (use a subquery with MAX)."
        ),
        "exercise_type": "sql",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "SELECT name, salary FROM employees\n"
            "WHERE salary = "
        ),
        "hint": "`WHERE salary = (SELECT MAX(salary) FROM employees)`",
        "expected_result": {
            "columns": ["name", "salary"],
            "rows": [["Frank", 105000.0]],
            "order_matters": False,
        },
        "test_config": {"setup_sql": COMMON_SETUP},
        "sort_order": 82,
    },
]


# ---------------------------------------------------------------------------
# SQL safety + execution + comparison
# ---------------------------------------------------------------------------

# Block obviously dangerous multi-statement / write patterns against practice DB.
# We still only run on ephemeral in-memory DB, so this is defense-in-depth.
_BLOCKED_SQL = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|ATTACH|DETACH|PRAGMA|REPLACE|"
    r"CREATE|TRUNCATE|GRANT|REVOKE|VACUUM)\b",
    re.IGNORECASE,
)


def _normalize_value(value: Any) -> Any:
    """Normalize SQLite values for comparison (bytes→str, leave floats)."""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return value


def _values_equal(a: Any, b: Any, float_tol: float = 0.0) -> bool:
    """Compare two cell values with optional float tolerance."""
    a = _normalize_value(a)
    b = _normalize_value(b)
    if a is None and b is None:
        return True
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if float_tol > 0:
            return abs(float(a) - float(b)) <= float_tol
        # Exact for integers; allow tiny float noise
        return abs(float(a) - float(b)) < 1e-6
    return str(a) == str(b)


def _normalize_columns(cols: list[str]) -> list[str]:
    return [c.lower().strip() for c in cols]


def compare_result_sets(
    actual_cols: list[str],
    actual_rows: list[tuple],
    expected: dict,
) -> tuple[bool, str]:
    """
    Compare query output to expected_result.
    Returns (passed, message).
    """
    exp_cols = _normalize_columns(expected.get("columns", []))
    exp_rows = expected.get("rows", [])
    order_matters = expected.get("order_matters", False)
    float_tol = float(expected.get("float_tolerance", 0.0))

    act_cols = _normalize_columns(actual_cols)

    if act_cols != exp_cols:
        return (
            False,
            f"Column mismatch.\n"
            f"  Expected: {expected.get('columns', [])}\n"
            f"  Got:      {actual_cols}",
        )

    if len(actual_rows) != len(exp_rows):
        return (
            False,
            f"Row count mismatch: expected {len(exp_rows)} row(s), "
            f"got {len(actual_rows)}.",
        )

    def row_key(row: list) -> tuple:
        # Sortable key for order-insensitive compare (stringify floats carefully)
        out = []
        for v in row:
            if isinstance(v, float):
                out.append(round(v, 6))
            else:
                out.append(v)
        return tuple(out)

    actual_list = [list(r) for r in actual_rows]
    expected_list = [list(r) for r in exp_rows]

    if not order_matters:
        actual_list = sorted(actual_list, key=row_key)
        expected_list = sorted(expected_list, key=row_key)

    for i, (act, exp) in enumerate(zip(actual_list, expected_list)):
        if len(act) != len(exp):
            return False, f"Row {i + 1}: column count differs."
        for j, (av, ev) in enumerate(zip(act, exp)):
            if not _values_equal(av, ev, float_tol):
                return (
                    False,
                    f"Row {i + 1}, column '{actual_cols[j]}': "
                    f"expected {ev!r}, got {av!r}.",
                )

    return True, "Correct! Your query returned the expected results."


def run_sql_exercise(user_sql: str, exercise: dict) -> dict[str, Any]:
    """
    Execute user SQL against an ephemeral practice database and grade it.

    Returns dict with keys: success (bool), message (str), columns, rows
    """
    sql = (user_sql or "").strip()
    if not sql:
        return {
            "success": False,
            "message": "Please enter a SQL query.",
            "columns": [],
            "rows": [],
        }

    # Strip trailing semicolon for single-statement checks
    cleaned = sql.rstrip().rstrip(";").strip()

    # Disallow multiple statements (simple heuristic)
    # Allow semicolons only as optional terminator
    body = cleaned
    if ";" in body:
        return {
            "success": False,
            "message": "Please submit a single SQL statement (no multiple statements).",
            "columns": [],
            "rows": [],
        }

    if _BLOCKED_SQL.search(cleaned):
        return {
            "success": False,
            "message": (
                "For safety, only SELECT queries are allowed in this practice environment. "
                "Remove any data-modifying keywords (INSERT, UPDATE, DELETE, DROP, etc.)."
            ),
            "columns": [],
            "rows": [],
        }

    # Must look like a SELECT (or WITH ... SELECT)
    if not re.match(r"^\s*(WITH|SELECT)\b", cleaned, re.IGNORECASE):
        return {
            "success": False,
            "message": "Your query should start with SELECT (or WITH for CTEs).",
            "columns": [],
            "rows": [],
        }

    test_config = exercise.get("test_config") or {}
    setup_sql = test_config.get("setup_sql", COMMON_SETUP)
    expected = exercise.get("expected_result") or {}

    try:
        conn = sqlite3.connect(":memory:")
        conn.executescript(setup_sql)
        cursor = conn.execute(cleaned)
        columns = [d[0] for d in cursor.description] if cursor.description else []
        rows = cursor.fetchall()
        conn.close()
    except sqlite3.Error as exc:
        return {
            "success": False,
            "message": f"SQL error: {exc}",
            "columns": [],
            "rows": [],
        }
    except Exception as exc:  # pragma: no cover
        return {
            "success": False,
            "message": f"Unexpected error: {exc}",
            "columns": [],
            "rows": [],
        }

    passed, message = compare_result_sets(columns, rows, expected)
    return {
        "success": passed,
        "message": message,
        "columns": columns,
        "rows": [list(r) for r in rows],
    }
