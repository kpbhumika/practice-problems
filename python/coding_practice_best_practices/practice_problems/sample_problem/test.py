import pytest

from .solution import SampleFibonacciProblem


class TestSampleFibonacciProblem:
    def setup_method(self):
        self.problem = SampleFibonacciProblem()

    def test_fib_0(self):
        """Test case 1: fib(0)"""
        result = self.problem.solution(0)
        expected = 0
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_fib_1(self):
        """Test case 2: fib(1)"""
        result = self.problem.solution(1)
        expected = 1
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_fib_4(self):
        """Test case 3: fib(4)"""
        result = self.problem.solution(4)
        expected = 3  # fib(4) = 0,1,1,2,3
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_fib_10(self):
        """Test case 4: fib(10)"""
        result = self.problem.solution(10)
        expected = 55
        assert result == expected, f"Expected {expected}, but got {result}"
