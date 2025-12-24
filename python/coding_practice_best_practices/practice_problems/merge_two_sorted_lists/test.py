from .solution import ListNode, MergeTwoSortedLists


class TestMergeTwoSortedLists:
    def setup_method(self):
        self.problem = MergeTwoSortedLists()

    def list_to_array(self, head: ListNode) -> list:
        """Helper function to convert linked list to array for testing."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result

    def array_to_list(self, arr: list) -> ListNode:
        """Helper function to convert array to linked list."""
        if not arr:
            return None
        head = ListNode(arr[0])
        current = head
        for val in arr[1:]:
            current.next = ListNode(val)
            current = current.next
        return head

    def test_case_1(self):
        """Test case 1: Basic merge - list1=[1,2,4], list2=[1,3,4]"""
        list1 = self.array_to_list([1, 2, 4])
        list2 = self.array_to_list([1, 3, 4])
        result = self.problem.solution(list1, list2)
        expected = [1, 1, 2, 3, 4, 4]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_2(self):
        """Test case 2: Empty lists - list1=[], list2=[]"""
        list1 = self.array_to_list([])
        list2 = self.array_to_list([])
        result = self.problem.solution(list1, list2)
        expected = []
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_3(self):
        """Test case 3: One empty list - list1=[], list2=[0]"""
        list1 = self.array_to_list([])
        list2 = self.array_to_list([0])
        result = self.problem.solution(list1, list2)
        expected = [0]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_4(self):
        """Test case 4: Different lengths - list1=[1,3,5,7], list2=[2,4]"""
        list1 = self.array_to_list([1, 3, 5, 7])
        list2 = self.array_to_list([2, 4])
        result = self.problem.solution(list1, list2)
        expected = [1, 2, 3, 4, 5, 7]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_5(self):
        """Test case 5: No overlap - list1=[1,2,3], list2=[4,5,6]"""
        list1 = self.array_to_list([1, 2, 3])
        list2 = self.array_to_list([4, 5, 6])
        result = self.problem.solution(list1, list2)
        expected = [1, 2, 3, 4, 5, 6]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_6(self):
        """Test case 6: Single element lists - list1=[1], list2=[2]"""
        list1 = self.array_to_list([1])
        list2 = self.array_to_list([2])
        result = self.problem.solution(list1, list2)
        expected = [1, 2]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_7(self):
        """Test case 7: All same values - list1=[1,1,1], list2=[1,1]"""
        list1 = self.array_to_list([1, 1, 1])
        list2 = self.array_to_list([1, 1])
        result = self.problem.solution(list1, list2)
        expected = [1, 1, 1, 1, 1]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"

    def test_case_8(self):
        """Test case 8: Negative numbers - list1=[-3,-1,0], list2=[-2,2,3]"""
        list1 = self.array_to_list([-3, -1, 0])
        list2 = self.array_to_list([-2, 2, 3])
        result = self.problem.solution(list1, list2)
        expected = [-3, -2, -1, 0, 2, 3]
        assert (
            self.list_to_array(result) == expected
        ), f"Expected {expected}, but got {self.list_to_array(result)}"
