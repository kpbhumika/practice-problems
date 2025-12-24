"""
Sample Problem: Fibonacci
Demonstrates the basic pattern for LeetCode problems.
"""


class SampleFibonacciProblem:
    def solution(self, n: int) -> int:
        """Calculate the nth Fibonacci number."""
        if n < 2:
            return n
        else:
            return self.solution(n - 1) + self.solution(n - 2)
