#!/usr/bin/env python3
"""
CLI runner for LeetCode practice problems.

Usage:
    python run.py <problem_name>
    python run.py                 # Lists available problems

Example:
    python run.py two_sum
"""

import sys
from pathlib import Path

import pytest


def get_available_problems():
    """Get list of available problem folders."""
    practice_problems_dir = Path(__file__).parent
    problems = []

    for item in practice_problems_dir.iterdir():
        if (
            item.is_dir()
            and not item.name.startswith(".")
            and not item.name.startswith("__")
        ):
            # Check if it has a test.py file
            if (item / "test.py").exists():
                problems.append(item.name)

    return sorted(problems)


def list_problems():
    """List all available problems."""
    problems = get_available_problems()

    if not problems:
        print("No problems found.")
        return

    print("Available problems:")
    print()
    for i, problem in enumerate(problems, 1):
        print(f"  {i}. {problem}")
    print()
    print("Usage: python run.py <problem_name>")
    print("Example: python run.py two_sum")


def run_problem_tests(problem_name, extra_args=None):
    """Run pytest tests for the specified problem."""
    practice_problems_dir = Path(__file__).parent
    problem_dir = practice_problems_dir / problem_name

    # Check if problem exists
    if not problem_dir.exists() or not problem_dir.is_dir():
        print(f"Error: Problem '{problem_name}' not found.")
        print()
        list_problems()
        return 1

    # Check if test.py exists
    test_file = problem_dir / "test.py"
    if not test_file.exists():
        print(f"Error: No test file found for problem '{problem_name}'")
        return 1

    # Run pytest on the problem's test file
    print(f"Running tests for '{problem_name}'...")
    print("-" * 60)

    # Build pytest arguments
    pytest_args = [str(test_file), "-v"]
    if extra_args:
        pytest_args.extend(extra_args)

    # Run pytest directly - returns exit code
    return pytest.main(pytest_args)


def main():
    if len(sys.argv) < 2:
        # No arguments provided, list available problems
        list_problems()
        return 0

    problem_name = sys.argv[1]

    # Handle help flags
    if problem_name in ["-h", "--help", "help"]:
        list_problems()
        return 0

    # Pass any extra arguments to pytest
    extra_args = sys.argv[2:] if len(sys.argv) > 2 else None

    # Run the problem tests
    return run_problem_tests(problem_name, extra_args)


if __name__ == "__main__":
    sys.exit(main())
