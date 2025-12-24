from .solution import RemoveDuplicatesFromSortedArray


class TestRemoveDuplicatesFromSortedArray:
    def setup_method(self):
        self.problem = RemoveDuplicatesFromSortedArray()

    def test_case_1(self):
        """Test case 1: Basic example with duplicates"""
        nums = [1, 1, 2]
        expected_k = 2
        expected_nums = [1, 2]
        k = self.problem.solution(nums)
        assert k == expected_k, f"Expected length {expected_k}, but got {k}"
        assert (
            nums[:k] == expected_nums
        ), f"Expected {expected_nums}, but got {nums[:k]}"

    def test_case_2(self):
        """Test case 2: Multiple duplicates"""
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        expected_k = 5
        expected_nums = [0, 1, 2, 3, 4]
        k = self.problem.solution(nums)
        assert k == expected_k, f"Expected length {expected_k}, but got {k}"
        assert (
            nums[:k] == expected_nums
        ), f"Expected {expected_nums}, but got {nums[:k]}"

    def test_case_3(self):
        """Test case 3: No duplicates"""
        nums = [1, 2, 3, 4, 5]
        expected_k = 5
        expected_nums = [1, 2, 3, 4, 5]
        k = self.problem.solution(nums)
        assert k == expected_k, f"Expected length {expected_k}, but got {k}"
        assert (
            nums[:k] == expected_nums
        ), f"Expected {expected_nums}, but got {nums[:k]}"

    def test_case_4(self):
        """Test case 4: All elements are the same"""
        nums = [1, 1, 1, 1]
        expected_k = 1
        expected_nums = [1]
        k = self.problem.solution(nums)
        assert k == expected_k, f"Expected length {expected_k}, but got {k}"
        assert (
            nums[:k] == expected_nums
        ), f"Expected {expected_nums}, but got {nums[:k]}"

    def test_case_5(self):
        """Test case 5: Single element"""
        nums = [1]
        expected_k = 1
        expected_nums = [1]
        k = self.problem.solution(nums)
        assert k == expected_k, f"Expected length {expected_k}, but got {k}"
        assert (
            nums[:k] == expected_nums
        ), f"Expected {expected_nums}, but got {nums[:k]}"
