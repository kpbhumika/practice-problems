"""
Practice problems main module.
Use run.py to execute tests for specific problems.
"""

import sys
from pathlib import Path

from practice_problems.sample_problem.solution import SampleFibonacciProblem

# Add the parent directory to the path to allow imports
sys.path.insert(0, str(Path(__file__).parent.parent))


if __name__ == "__main__":
    # Example usage
    problem = SampleFibonacciProblem()
    n = 10
    result = problem.solution(n)
    print(f"Fibonacci({n}) = {result}")
    print("\nTo run tests, use: python run.py sample_problem")
