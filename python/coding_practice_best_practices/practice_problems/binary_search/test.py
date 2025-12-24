from .solution import BinarySearch


class TestBinarySearch:
    def setup_method(self):
        """Initialize the BinarySearch instance before each test"""
        self.problem = BinarySearch()

    def test_case_1(self):
        """Test case 1: Target exists in the middle-right of array"""
        nums = [-1, 0, 3, 5, 9, 12]
        target = 9
        result = self.problem.solution(nums, target)
        expected = 4
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_2(self):
        """Test case 2: Target does not exist"""
        nums = [-1, 0, 3, 5, 9, 12]
        target = 2
        result = self.problem.solution(nums, target)
        expected = -1
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_3(self):
        """Test case 3: Single element array - target exists"""
        nums = [5]
        target = 5
        result = self.problem.solution(nums, target)
        expected = 0
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_4(self):
        """Test case 4: Single element array - target doesn't exist"""
        nums = [5]
        target = -5
        result = self.problem.solution(nums, target)
        expected = -1
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_5(self):
        """Test case 5: Target is the first element"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        target = 1
        result = self.problem.solution(nums, target)
        expected = 0
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_6(self):
        """Test case 6: Target is the last element"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        target = 10
        result = self.problem.solution(nums, target)
        expected = 9
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_7(self):
        """Test case 7: Target is in the exact middle"""
        nums = [1, 2, 3, 4, 5, 6, 7]
        target = 4
        result = self.problem.solution(nums, target)
        expected = 3
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_8(self):
        """Test case 8: Large array with negative and positive numbers"""
        nums = [-100, -50, -25, -10, 0, 10, 25, 50, 100]
        target = -25
        result = self.problem.solution(nums, target)
        expected = 2
        assert result == expected, f"Expected {expected}, but got {result}"
