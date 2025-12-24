"""
Basic test file - tests are now in each problem's folder.
Use: python run.py <problem_name> to run tests.
"""

from practice_problems.sample_problem.solution import SampleFibonacciProblem


def test_fib() -> None:
    problem = SampleFibonacciProblem()
    assert problem.solution(0) == 0
    assert problem.solution(1) == 1
    assert problem.solution(2) == 1
    assert problem.solution(3) == 2
    assert problem.solution(4) == 3
    assert problem.solution(5) == 5
    assert problem.solution(10) == 55
