from .solution import RemoveElement


class TestRemoveElement:
    def setup_method(self):
        self.problem = RemoveElement()

    def test_case_1(self):
        """Test case 1: Basic example with duplicates"""
        nums = [3, 2, 2, 3]
        val = 3
        result = self.problem.solution(nums, val)
        expected_k = 2
        expected_values = [2, 2]
        assert result == expected_k, f"Expected k={expected_k}, but got k={result}"
        # Check that the first k elements are correct (order doesn't matter)
        assert sorted(nums[:result]) == sorted(
            expected_values
        ), f"Expected first {expected_k} elements to be {expected_values}, but got {nums[:result]}"

    def test_case_2(self):
        """Test case 2: Multiple different values"""
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        val = 2
        result = self.problem.solution(nums, val)
        expected_k = 5
        expected_values = [0, 1, 3, 0, 4]
        assert result == expected_k, f"Expected k={expected_k}, but got k={result}"
        # Check that the first k elements are correct (order doesn't matter)
        assert sorted(nums[:result]) == sorted(
            expected_values
        ), f"Expected first {expected_k} elements to be {expected_values}, but got {nums[:result]}"

    def test_case_3(self):
        """Test case 3: All elements are the target value"""
        nums = [2, 2, 2, 2]
        val = 2
        result = self.problem.solution(nums, val)
        expected_k = 0
        assert result == expected_k, f"Expected k={expected_k}, but got k={result}"

    def test_case_4(self):
        """Test case 4: No elements match the target value"""
        nums = [1, 2, 3, 4, 5]
        val = 6
        result = self.problem.solution(nums, val)
        expected_k = 5
        expected_values = [1, 2, 3, 4, 5]
        assert result == expected_k, f"Expected k={expected_k}, but got k={result}"
        assert sorted(nums[:result]) == sorted(
            expected_values
        ), f"Expected first {expected_k} elements to be {expected_values}, but got {nums[:result]}"

    def test_case_5(self):
        """Test case 5: Single element array - remove"""
        nums = [1]
        val = 1
        result = self.problem.solution(nums, val)
        expected_k = 0
        assert result == expected_k, f"Expected k={expected_k}, but got k={result}"

    def test_case_6(self):
        """Test case 6: Single element array - keep"""
        nums = [1]
        val = 2
        result = self.problem.solution(nums, val)
        expected_k = 1
        assert result == expected_k, f"Expected k={expected_k}, but got k={result}"
        assert nums[0] == 1, f"Expected first element to be 1, but got {nums[0]}"
