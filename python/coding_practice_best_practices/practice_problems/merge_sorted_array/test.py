from .solution import MergeSortedArray


class TestMergeSortedArray:
    def setup_method(self):
        self.problem = MergeSortedArray()

    def test_case_1(self):
        """Test case 1: Basic merge with both arrays having elements"""
        nums1 = [1, 2, 3, 0, 0, 0]
        m = 3
        nums2 = [2, 5, 6]
        n = 3
        self.problem.solution(nums1, m, nums2, n)
        expected = [1, 2, 2, 3, 5, 6]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_2(self):
        """Test case 2: nums2 is empty"""
        nums1 = [1]
        m = 1
        nums2 = []
        n = 0
        self.problem.solution(nums1, m, nums2, n)
        expected = [1]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_3(self):
        """Test case 3: nums1 is empty (all elements from nums2)"""
        nums1 = [0]
        m = 0
        nums2 = [1]
        n = 1
        self.problem.solution(nums1, m, nums2, n)
        expected = [1]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_4(self):
        """Test case 4: All elements in nums2 are smaller"""
        nums1 = [4, 5, 6, 0, 0, 0]
        m = 3
        nums2 = [1, 2, 3]
        n = 3
        self.problem.solution(nums1, m, nums2, n)
        expected = [1, 2, 3, 4, 5, 6]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_5(self):
        """Test case 5: All elements in nums2 are larger"""
        nums1 = [1, 2, 3, 0, 0, 0]
        m = 3
        nums2 = [4, 5, 6]
        n = 3
        self.problem.solution(nums1, m, nums2, n)
        expected = [1, 2, 3, 4, 5, 6]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_6(self):
        """Test case 6: Interleaved elements"""
        nums1 = [1, 3, 5, 0, 0, 0]
        m = 3
        nums2 = [2, 4, 6]
        n = 3
        self.problem.solution(nums1, m, nums2, n)
        expected = [1, 2, 3, 4, 5, 6]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_7(self):
        """Test case 7: Duplicate elements"""
        nums1 = [1, 2, 2, 0, 0, 0]
        m = 3
        nums2 = [2, 2, 3]
        n = 3
        self.problem.solution(nums1, m, nums2, n)
        expected = [1, 2, 2, 2, 2, 3]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

    def test_case_8(self):
        """Test case 8: Single element in each array"""
        nums1 = [2, 0]
        m = 1
        nums2 = [1]
        n = 1
        self.problem.solution(nums1, m, nums2, n)
        expected = [1, 2]
        assert nums1 == expected, f"Expected {expected}, but got {nums1}"

