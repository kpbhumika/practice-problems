"""
Example pytest test file for LeetCode problems.

Note: Tests are now located in each problem's folder.
This file demonstrates advanced pytest features.
"""

import sys
from pathlib import Path

import pytest

# Add project root to path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from python.coding_practice_best_practices.practice_problems.sample_problem.solution import \
    SampleFibonacciProblem


class TestFibonacci:
    """Test suite for Fibonacci problem."""

    def setup_method(self):
        """Setup test fixtures."""
        self.problem = SampleFibonacciProblem()

    def test_fib_base_case_zero(self):
        """Test fibonacci of 0."""
        assert self.problem.solution(0) == 0

    def test_fib_base_case_one(self):
        """Test fibonacci of 1."""
        assert self.problem.solution(1) == 1

    def test_fib_small_number(self):
        """Test fibonacci of small number."""
        assert self.problem.solution(4) == 3

    def test_fib_medium_number(self):
        """Test fibonacci of medium number."""
        assert self.problem.solution(10) == 55

    @pytest.mark.parametrize(
        "n,expected",
        [
            (0, 0),
            (1, 1),
            (2, 1),
            (3, 2),
            (4, 3),
            (5, 5),
            (6, 8),
            (7, 13),
        ],
    )
    def test_fib_parametrized(self, n, expected):
        """Test fibonacci with multiple inputs using parametrize."""
        assert self.problem.solution(n) == expected
