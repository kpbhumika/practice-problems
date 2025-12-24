from .solution import TwoSum


class TestTwoSum:
    def setup_method(self):
        self.problem = TwoSum()

    def test_case_1(self):
        """Test case 1: Basic example"""
        nums = [2, 7, 11, 15]
        target = 9
        result = self.problem.solution(nums, target)
        expected = [0, 1]
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_2(self):
        """Test case 2: Middle elements"""
        nums = [3, 2, 4]
        target = 6
        result = self.problem.solution(nums, target)
        expected = [1, 2]
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_3(self):
        """Test case 3: Duplicate numbers"""
        nums = [3, 3]
        target = 6
        result = self.problem.solution(nums, target)
        expected = [0, 1]
        assert result == expected, f"Expected {expected}, but got {result}"
