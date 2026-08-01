"""
Python exercise definitions and sandboxed automatic checker.

User code is executed with restricted builtins. Tests may check:
  - printed stdout
  - return values of a named function with multiple cases
"""

from __future__ import annotations

import io
import traceback
from contextlib import redirect_stdout
from typing import Any

# Safe builtins exposed to student code
_SAFE_BUILTINS: dict[str, Any] = {
    "abs": abs,
    "all": all,
    "any": any,
    "bool": bool,
    "dict": dict,
    "enumerate": enumerate,
    "filter": filter,
    "float": float,
    "int": int,
    "len": len,
    "list": list,
    "map": map,
    "max": max,
    "min": min,
    "print": print,
    "range": range,
    "reversed": reversed,
    "round": round,
    "set": set,
    "sorted": sorted,
    "str": str,
    "sum": sum,
    "tuple": tuple,
    "zip": zip,
    "True": True,
    "False": False,
    "None": None,
    "isinstance": isinstance,
    "type": type,
    "Exception": Exception,
    "ValueError": ValueError,
    "TypeError": TypeError,
    "KeyError": KeyError,
    "IndexError": IndexError,
}


# ---------------------------------------------------------------------------
# Exercise catalog
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Exercise catalog (27 Python exercises — 3x original set)
# ---------------------------------------------------------------------------

PYTHON_EXERCISE_DEFS: list[dict[str, Any]] = [
    {
        "slug": "py-hello-variables",
        "title": "Hello Variables",
        "description": (
            "Create three variables:\n"
            "- `name` set to the string `\"Ada\"`\n"
            "- `age` set to the integer `36`\n"
            "- `is_programmer` set to `True`\n\n"
            "Then **print** them in this exact format (one line):\n"
            "`Ada is 36 years old. Programmer: True`"
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": (
            'name = "Ada"\n'
            "age = 36\n"
            "is_programmer = True\n\n"
            "# Print: Ada is 36 years old. Programmer: True\n"
            "print()\n"
        ),
        "hint": 'Use an f-string: print(f"{name} is {age} years old. Programmer: {is_programmer}")',
        "expected_result": {"mode": "stdout", "stdout": "Ada is 36 years old. Programmer: True"},
        "test_config": {"mode": "stdout"},
        "sort_order": 110,
    },
    {
        "slug": "py-add-two-numbers",
        "title": "Add Two Numbers",
        "description": (
            "Write a function `add(a, b)` that returns the sum of `a` and `b`."
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def add(a, b):\n    # Return the sum\n    pass\n",
        "hint": "return a + b",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "add",
            "test_cases": [
                {"args": [1, 2], "expected": 3},
                {"args": [0, 0], "expected": 0},
                {"args": [-5, 10], "expected": 5},
                {"args": [100, 250], "expected": 350},
            ],
        },
        "sort_order": 112,
    },
    {
        "slug": "py-even-or-odd",
        "title": "Even or Odd",
        "description": (
            "Write a function `even_or_odd(n)` that returns:\n"
            '- `"even"` if `n` is divisible by 2\n'
            '- `"odd"` otherwise\n\n'
            "Do not print — **return** the string."
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": 'def even_or_odd(n):\n    # Return "even" or "odd"\n    pass\n',
        "hint": "n % 2 == 0 means even.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "even_or_odd",
            "test_cases": [
                {"args": [2], "expected": "even"},
                {"args": [3], "expected": "odd"},
                {"args": [0], "expected": "even"},
                {"args": [-5], "expected": "odd"},
                {"args": [100], "expected": "even"},
            ],
        },
        "sort_order": 120,
    },
    {
        "slug": "py-sum-with-loop",
        "title": "Sum with a Loop",
        "description": (
            "Write a function `sum_to_n(n)` that returns the sum of all integers "
            "from `1` to `n` inclusive, using a **loop**.\n\n"
            "Example: `sum_to_n(5)` → `15`."
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": (
            "def sum_to_n(n):\n"
            "    total = 0\n"
            "    # Use a for-loop to add numbers from 1 to n\n"
            "    pass\n"
        ),
        "hint": "for i in range(1, n + 1): total += i",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "sum_to_n",
            "test_cases": [
                {"args": [1], "expected": 1},
                {"args": [5], "expected": 15},
                {"args": [10], "expected": 55},
                {"args": [0], "expected": 0},
            ],
        },
        "sort_order": 130,
    },
    {
        "slug": "py-greet-function",
        "title": "Greet Function",
        "description": (
            "Write a function `greet(name, excited=False)` that returns:\n"
            '- If `excited` is False: `"Hello, {name}."`\n'
            '- If `excited` is True: `"Hello, {name}!"`'
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def greet(name, excited=False):\n    # Return the greeting string\n    pass\n",
        "hint": 'Choose "." or "!" based on excited.',
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "greet",
            "test_cases": [
                {"args": ["World"], "expected": "Hello, World."},
                {"args": ["Ada", True], "expected": "Hello, Ada!"},
                {"args": ["Bob", False], "expected": "Hello, Bob."},
                {"kwargs": {"name": "Eve", "excited": True}, "expected": "Hello, Eve!"},
            ],
        },
        "sort_order": 140,
    },
    {
        "slug": "py-absolute-value",
        "title": "Absolute Value",
        "description": (
            "Write a function `my_abs(n)` that returns the absolute value of `n` "
            "**without** calling the built-in `abs`."
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def my_abs(n):\n    # Return |n| without using abs()\n    pass\n",
        "hint": "If n < 0, return -n; otherwise return n.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "my_abs",
            "test_cases": [
                {"args": [5], "expected": 5},
                {"args": [-3], "expected": 3},
                {"args": [0], "expected": 0},
                {"args": [-100], "expected": 100},
            ],
        },
        "sort_order": 142,
    },
    {
        "slug": "py-string-length",
        "title": "String Length",
        "description": "Write a function `str_len(s)` that returns the length of string `s`.",
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def str_len(s):\n    pass\n",
        "hint": "return len(s)",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "str_len",
            "test_cases": [
                {"args": ["hi"], "expected": 2},
                {"args": [""], "expected": 0},
                {"args": ["Python"], "expected": 6},
            ],
        },
        "sort_order": 144,
    },
    {
        "slug": "py-repeat-string",
        "title": "Repeat String",
        "description": (
            "Write a function `repeat(s, n)` that returns string `s` repeated `n` times.\n"
            'Example: `repeat("ha", 3)` → `"hahaha"`.'
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def repeat(s, n):\n    pass\n",
        "hint": "return s * n",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "repeat",
            "test_cases": [
                {"args": ["ha", 3], "expected": "hahaha"},
                {"args": ["x", 1], "expected": "x"},
                {"args": ["ab", 0], "expected": ""},
            ],
        },
        "sort_order": 146,
    },
    {
        "slug": "py-max-of-three",
        "title": "Max of Three",
        "description": (
            "Write a function `max_of_three(a, b, c)` that returns the largest of three numbers."
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def max_of_three(a, b, c):\n    pass\n",
        "hint": "You may use max(a, b, c) or if/elif chains.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "max_of_three",
            "test_cases": [
                {"args": [1, 2, 3], "expected": 3},
                {"args": [10, 5, 10], "expected": 10},
                {"args": [-1, -5, -3], "expected": -1},
            ],
        },
        "sort_order": 148,
    },
    {
        "slug": "py-celsius-to-fahrenheit",
        "title": "Celsius to Fahrenheit",
        "description": (
            "Write a function `c_to_f(c)` that converts Celsius to Fahrenheit:\n"
            "`F = C * 9/5 + 32`."
        ),
        "exercise_type": "python",
        "difficulty": "Beginner",
        "points": 10,
        "starter_code": "def c_to_f(c):\n    pass\n",
        "hint": "return c * 9 / 5 + 32",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "c_to_f",
            "test_cases": [
                {"args": [0], "expected": 32.0},
                {"args": [100], "expected": 212.0},
                {"args": [-40], "expected": -40.0},
            ],
        },
        "sort_order": 149,
    },
    {
        "slug": "py-list-maximum",
        "title": "List Maximum",
        "description": (
            "Write a function `find_max(nums)` that returns the largest number "
            "in a list **without** using the built-in `max()`.\n"
            "If the list is empty, return `None`."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def find_max(nums):\n    # Return the largest value without using max()\n    pass\n",
        "hint": "Track a running best while looping.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "find_max",
            "test_cases": [
                {"args": [[1, 5, 3, 9, 2]], "expected": 9},
                {"args": [[-1, -5, -3]], "expected": -1},
                {"args": [[42]], "expected": 42},
                {"args": [[]], "expected": None},
            ],
        },
        "sort_order": 150,
    },
    {
        "slug": "py-word-frequency",
        "title": "Word Frequency",
        "description": (
            "Write a function `word_count(text)` that returns a dictionary "
            "mapping each word to how many times it appears.\n"
            "Split on spaces; counting is case-sensitive."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def word_count(text):\n    # Return a dict of word -> count\n    pass\n",
        "hint": "Split with text.split(), update a dictionary.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "word_count",
            "test_cases": [
                {"args": ["to be or not to be"], "expected": {"to": 2, "be": 2, "or": 1, "not": 1}},
                {"args": ["hello"], "expected": {"hello": 1}},
                {"args": [""], "expected": {}},
                {"args": ["a a a b b"], "expected": {"a": 3, "b": 2}},
            ],
        },
        "sort_order": 160,
    },
    {
        "slug": "py-fizzbuzz",
        "title": "FizzBuzz",
        "description": (
            "Write a function `fizzbuzz(n)` that returns a list of strings for 1..n:\n"
            '- multiples of 3 → `"Fizz"`\n'
            '- multiples of 5 → `"Buzz"`\n'
            '- multiples of both → `"FizzBuzz"`\n'
            "- otherwise the number as a string"
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def fizzbuzz(n):\n    result = []\n    # Build and return the list\n    pass\n",
        "hint": "Check divisibility by 15 first, then 3, then 5.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "fizzbuzz",
            "test_cases": [
                {"args": [5], "expected": ["1", "2", "Fizz", "4", "Buzz"]},
                {"args": [15], "expected": [
                    "1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8",
                    "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz",
                ]},
                {"args": [1], "expected": ["1"]},
            ],
        },
        "sort_order": 170,
    },
    {
        "slug": "py-reverse-list",
        "title": "Reverse a List",
        "description": (
            "Write a function `reverse_list(items)` that returns a **new** list "
            "with elements in reverse order (do not use `.reverse()` in-place; "
            "returning `items[::-1]` is fine)."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def reverse_list(items):\n    pass\n",
        "hint": "return items[::-1] or build a new list in a loop.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "reverse_list",
            "test_cases": [
                {"args": [[1, 2, 3]], "expected": [3, 2, 1]},
                {"args": [["a"]], "expected": ["a"]},
                {"args": [[]], "expected": []},
            ],
        },
        "sort_order": 172,
    },
    {
        "slug": "py-unique-items",
        "title": "Unique Items",
        "description": (
            "Write a function `unique(items)` that returns a list of unique values "
            "from `items`, **preserving first-seen order**."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def unique(items):\n    pass\n",
        "hint": "Track seen values in a set; append only if not seen.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "unique",
            "test_cases": [
                {"args": [[1, 2, 1, 3, 2]], "expected": [1, 2, 3]},
                {"args": [["a", "a", "b"]], "expected": ["a", "b"]},
                {"args": [[]], "expected": []},
            ],
        },
        "sort_order": 174,
    },
    {
        "slug": "py-count-vowels",
        "title": "Count Vowels",
        "description": (
            "Write a function `count_vowels(s)` that returns how many vowels "
            "(a, e, i, o, u — case insensitive) appear in `s`."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def count_vowels(s):\n    pass\n",
        "hint": "Lowercase the string; check membership in 'aeiou'.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "count_vowels",
            "test_cases": [
                {"args": ["hello"], "expected": 2},
                {"args": ["AEIOU"], "expected": 5},
                {"args": ["xyz"], "expected": 0},
                {"args": ["Beautiful"], "expected": 5},
            ],
        },
        "sort_order": 176,
    },
    {
        "slug": "py-flatten-once",
        "title": "Flatten One Level",
        "description": (
            "Write a function `flatten(nested)` that flattens a list of lists "
            "one level deep.\n"
            "Example: `flatten([[1, 2], [3], [4, 5]])` → `[1, 2, 3, 4, 5]`."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def flatten(nested):\n    pass\n",
        "hint": "Loop outer then inner lists and append to a result.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "flatten",
            "test_cases": [
                {"args": [[[1, 2], [3], [4, 5]]], "expected": [1, 2, 3, 4, 5]},
                {"args": [[[], [1]]], "expected": [1]},
                {"args": [[]], "expected": []},
            ],
        },
        "sort_order": 178,
    },
    {
        "slug": "py-dict-get-default",
        "title": "Safe Dictionary Get",
        "description": (
            "Write a function `safe_get(d, key, default=None)` that returns "
            "`d[key]` if the key exists, otherwise `default`."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def safe_get(d, key, default=None):\n    pass\n",
        "hint": "Use `key in d` or `d.get(key, default)`.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "safe_get",
            "test_cases": [
                {"args": [{"a": 1}, "a"], "expected": 1},
                {"args": [{"a": 1}, "b"], "expected": None},
                {"args": [{"a": 1}, "b", 0], "expected": 0},
            ],
        },
        "sort_order": 179,
    },
    {
        "slug": "py-running-total",
        "title": "Running Total",
        "description": (
            "Write a function `running_total(nums)` that returns a list where "
            "each element is the sum of all elements up to that index.\n"
            "Example: `running_total([1, 2, 3])` → `[1, 3, 6]`."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def running_total(nums):\n    pass\n",
        "hint": "Keep a cumulative sum while iterating.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "running_total",
            "test_cases": [
                {"args": [[1, 2, 3]], "expected": [1, 3, 6]},
                {"args": [[5]], "expected": [5]},
                {"args": [[]], "expected": []},
                {"args": [[10, -2, 3]], "expected": [10, 8, 11]},
            ],
        },
        "sort_order": 181,
    },
    {
        "slug": "py-is-palindrome",
        "title": "Is Palindrome",
        "description": (
            "Write a function `is_palindrome(s)` that returns `True` if `s` "
            "reads the same forwards and backwards (case-sensitive, no cleanup)."
        ),
        "exercise_type": "python",
        "difficulty": "Intermediate",
        "points": 20,
        "starter_code": "def is_palindrome(s):\n    pass\n",
        "hint": "Compare s to s[::-1].",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "is_palindrome",
            "test_cases": [
                {"args": ["racecar"], "expected": True},
                {"args": ["hello"], "expected": False},
                {"args": [""], "expected": True},
                {"args": ["abba"], "expected": True},
                {"args": ["Abba"], "expected": False},
            ],
        },
        "sort_order": 182,
    },
    {
        "slug": "py-binary-search",
        "title": "Binary Search",
        "description": (
            "Write a function `binary_search(arr, target)` that searches for "
            "`target` in a **sorted** list and returns its index, or `-1` if not found."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": (
            "def binary_search(arr, target):\n"
            "    left, right = 0, len(arr) - 1\n"
            "    # Implement binary search; return index or -1\n"
            "    pass\n"
        ),
        "hint": "mid = (left + right) // 2; shrink the half that cannot contain the target.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "binary_search",
            "test_cases": [
                {"args": [[1, 3, 5, 7, 9], 5], "expected": 2},
                {"args": [[1, 3, 5, 7, 9], 1], "expected": 0},
                {"args": [[1, 3, 5, 7, 9], 9], "expected": 4},
                {"args": [[1, 3, 5, 7, 9], 4], "expected": -1},
                {"args": [[], 1], "expected": -1},
                {"args": [[42], 42], "expected": 0},
            ],
        },
        "sort_order": 190,
    },
    {
        "slug": "py-two-sum",
        "title": "Two Sum",
        "description": (
            "Write a function `two_sum(nums, target)` that returns indices `[i, j]` "
            "such that `nums[i] + nums[j] == target` (ascending indices). "
            "Assume exactly one solution."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": "def two_sum(nums, target):\n    # Return [i, j]\n    pass\n",
        "hint": "Dictionary mapping value → index; check target - x.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "two_sum",
            "test_cases": [
                {"args": [[2, 7, 11, 15], 9], "expected": [0, 1]},
                {"args": [[3, 2, 4], 6], "expected": [1, 2]},
                {"args": [[3, 3], 6], "expected": [0, 1]},
                {"args": [[1, 5, 3, 7], 8], "expected": [1, 2]},
            ],
        },
        "sort_order": 200,
    },
    {
        "slug": "py-factorial",
        "title": "Factorial",
        "description": (
            "Write a function `factorial(n)` that returns n! for n >= 0 "
            "(0! = 1). Use a loop or recursion."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": "def factorial(n):\n    pass\n",
        "hint": "Start result at 1; multiply by each k from 1..n.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "factorial",
            "test_cases": [
                {"args": [0], "expected": 1},
                {"args": [1], "expected": 1},
                {"args": [5], "expected": 120},
                {"args": [7], "expected": 5040},
            ],
        },
        "sort_order": 202,
    },
    {
        "slug": "py-fibonacci",
        "title": "Nth Fibonacci",
        "description": (
            "Write a function `fib(n)` that returns the n-th Fibonacci number "
            "where `fib(0)=0`, `fib(1)=1`, `fib(2)=1`, ..."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": "def fib(n):\n    pass\n",
        "hint": "Keep two previous values and iterate up to n.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "fib",
            "test_cases": [
                {"args": [0], "expected": 0},
                {"args": [1], "expected": 1},
                {"args": [6], "expected": 8},
                {"args": [10], "expected": 55},
            ],
        },
        "sort_order": 204,
    },
    {
        "slug": "py-merge-sorted",
        "title": "Merge Sorted Lists",
        "description": (
            "Write a function `merge_sorted(a, b)` that merges two **sorted** "
            "lists into one sorted list."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": "def merge_sorted(a, b):\n    pass\n",
        "hint": "Two-pointer merge, or sorted(a + b).",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "merge_sorted",
            "test_cases": [
                {"args": [[1, 3, 5], [2, 4, 6]], "expected": [1, 2, 3, 4, 5, 6]},
                {"args": [[], [1, 2]], "expected": [1, 2]},
                {"args": [[1], []], "expected": [1]},
                {"args": [[1, 1], [1, 2]], "expected": [1, 1, 1, 2]},
            ],
        },
        "sort_order": 206,
    },
    {
        "slug": "py-anagram-check",
        "title": "Anagram Check",
        "description": (
            "Write a function `are_anagrams(a, b)` that returns `True` if `a` and `b` "
            "contain the same characters with the same frequencies (case-sensitive)."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": "def are_anagrams(a, b):\n    pass\n",
        "hint": "sorted(a) == sorted(b), or count character frequencies.",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "are_anagrams",
            "test_cases": [
                {"args": ["listen", "silent"], "expected": True},
                {"args": ["hello", "world"], "expected": False},
                {"args": ["aabb", "abab"], "expected": True},
                {"args": ["a", "A"], "expected": False},
            ],
        },
        "sort_order": 208,
    },
    {
        "slug": "py-matrix-sum",
        "title": "Matrix Sum",
        "description": (
            "Write a function `matrix_sum(matrix)` that returns the sum of all "
            "numbers in a 2D list (list of rows)."
        ),
        "exercise_type": "python",
        "difficulty": "Advanced",
        "points": 30,
        "starter_code": "def matrix_sum(matrix):\n    pass\n",
        "hint": "Nested loops, or sum(sum(row) for row in matrix).",
        "expected_result": {"mode": "function"},
        "test_config": {
            "mode": "function",
            "function_name": "matrix_sum",
            "test_cases": [
                {"args": [[[1, 2], [3, 4]]], "expected": 10},
                {"args": [[[5]]], "expected": 5},
                {"args": [[]], "expected": 0},
                {"args": [[[1, -1], [2, -2]]], "expected": 0},
            ],
        },
        "sort_order": 210,
    },
]


# ---------------------------------------------------------------------------
# Sandbox execution
# ---------------------------------------------------------------------------

def _build_globals() -> dict[str, Any]:
    return {"__builtins__": dict(_SAFE_BUILTINS)}


def _run_user_code(code: str) -> tuple[dict[str, Any], str, str | None]:
    """
    Execute user code in a restricted namespace.
    Returns (namespace, stdout_text, error_message_or_None).
    """
    namespace = _build_globals()
    stdout_buf = io.StringIO()
    try:
        with redirect_stdout(stdout_buf):
            exec(code, namespace, namespace)  # noqa: S102 — intentional sandbox
        return namespace, stdout_buf.getvalue(), None
    except Exception:
        return namespace, stdout_buf.getvalue(), traceback.format_exc(limit=3)


def _call_function(
    namespace: dict,
    function_name: str,
    case: dict,
) -> tuple[Any, str | None]:
    """Call a function from the namespace with args/kwargs from a test case."""
    if function_name not in namespace or not callable(namespace[function_name]):
        return None, f"Function `{function_name}` was not defined."

    fn = namespace[function_name]
    args = case.get("args", [])
    kwargs = case.get("kwargs", {})
    try:
        result = fn(*args, **kwargs)
        return result, None
    except Exception as exc:
        return None, f"Error calling `{function_name}({args}, {kwargs})`: {exc}"


def _values_match(actual: Any, expected: Any) -> bool:
    """Loose equality for exercise results (lists, dicts, numbers)."""
    if isinstance(expected, float) and isinstance(actual, (int, float)):
        return abs(float(actual) - expected) < 1e-6
    if isinstance(expected, list) and isinstance(actual, (list, tuple)):
        if len(actual) != len(expected):
            return False
        return all(_values_match(a, e) for a, e in zip(actual, expected))
    if isinstance(expected, dict) and isinstance(actual, dict):
        if set(actual.keys()) != set(expected.keys()):
            return False
        return all(_values_match(actual[k], expected[k]) for k in expected)
    return actual == expected


def run_python_exercise(user_code: str, exercise: dict) -> dict[str, Any]:
    """
    Grade user Python code against the exercise's test_config.

    Returns: success, message, details (optional list of per-case results)
    """
    code = (user_code or "").strip()
    if not code:
        return {"success": False, "message": "Please enter some Python code.", "details": []}

    # Soft block on obvious dangerous patterns
    lowered = code.lower()
    banned_snippets = [
        "__import__",
        "import os",
        "import sys",
        "import subprocess",
        "open(",
        "eval(",
        "exec(",
        "compile(",
        "__builtins__",
        "breakpoint(",
    ]
    for snippet in banned_snippets:
        if snippet in lowered or snippet in code:
            return {
                "success": False,
                "message": (
                    f"For safety, `{snippet}` is not allowed in this practice environment. "
                    "Stick to basic Python constructs."
                ),
                "details": [],
            }

    test_config = exercise.get("test_config") or {}
    mode = test_config.get("mode") or (exercise.get("expected_result") or {}).get("mode", "stdout")

    namespace, stdout_text, exec_error = _run_user_code(code)
    if exec_error:
        # Show a cleaner last line if possible
        last = exec_error.strip().splitlines()[-1] if exec_error.strip() else exec_error
        return {
            "success": False,
            "message": f"Your code raised an error:\n{last}",
            "details": [],
            "stdout": stdout_text,
        }

    if mode == "stdout":
        expected_stdout = (exercise.get("expected_result") or {}).get("stdout", "")
        actual = stdout_text.strip()
        expected = str(expected_stdout).strip()
        if actual == expected:
            return {
                "success": True,
                "message": "Correct! Your program printed the expected output.",
                "details": [],
                "stdout": stdout_text,
            }
        return {
            "success": False,
            "message": (
                "Output did not match.\n"
                f"  Expected: {expected!r}\n"
                f"  Got:      {actual!r}"
            ),
            "details": [],
            "stdout": stdout_text,
        }

    # function mode
    function_name = test_config.get("function_name", "")
    test_cases = test_config.get("test_cases", [])
    details: list[str] = []
    all_passed = True

    for i, case in enumerate(test_cases, start=1):
        result, err = _call_function(namespace, function_name, case)
        expected = case.get("expected")
        args = case.get("args", [])
        kwargs = case.get("kwargs", {})
        call_desc = f"{function_name}({args}" + (f", {kwargs}" if kwargs else "") + ")"

        if err:
            all_passed = False
            details.append(f"❌ Test {i}: {err}")
            continue

        if _values_match(result, expected):
            details.append(f"✅ Test {i}: {call_desc} → {result!r}")
        else:
            all_passed = False
            details.append(
                f"❌ Test {i}: {call_desc}\n"
                f"    Expected: {expected!r}\n"
                f"    Got:      {result!r}"
            )

    if all_passed:
        return {
            "success": True,
            "message": f"Correct! All {len(test_cases)} test case(s) passed.",
            "details": details,
            "stdout": stdout_text,
        }

    failed = sum(1 for d in details if d.startswith("❌"))
    return {
        "success": False,
        "message": f"{failed} of {len(test_cases)} test case(s) failed.",
        "details": details,
        "stdout": stdout_text,
    }
