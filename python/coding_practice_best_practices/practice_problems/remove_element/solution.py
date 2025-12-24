"""
LeetCode Problem: Remove Element
Difficulty: Easy

Given an integer array nums and an integer val,
remove all occurrences of val in nums in-place.
The order of the elements may be changed.
Then return the number of elements in nums which are not equal to val.
"""

from typing import List


class RemoveElementAISolution:
    def swap(self, nums: List[int], position_1: int, position_2: int):
        temp = nums[position_1]
        nums[position_1] = nums[position_2]
        nums[position_2] = temp

    def solution(self, nums: List[int], val: int) -> int:
        """
        Remove all occurrences of val from nums in-place.

        Args:
            nums: List of integers to modify in-place
            val: Value to remove from the list

        Returns:
            k: Number of elements in nums which are not equal to val

        Note: The first k elements of nums should
              contain the elements which are not equal to val.
              The remaining elements of nums are not
              important as well as the size of nums.
        """
        # Two-pointer approach: left moves forward, right moves backward
        left_pointer = 0
        right_pointer = len(nums) - 1

        while left_pointer <= right_pointer:
            # If left pointer finds a val element
            if nums[left_pointer] == val:
                # Swap with right pointer and shrink from the right
                self.swap(nums, left_pointer, right_pointer)
                right_pointer -= 1
            else:
                # Left element is not val, keep it and move forward
                left_pointer += 1

        # left_pointer now points to where the next element would go
        # which is exactly the count of non-val elements
        return left_pointer


class RemoveElement:
    def swap(self, nums: List[int], position_1: int, position_2: int):
        temp = nums[position_1]
        nums[position_1] = nums[position_2]
        nums[position_2] = temp

    def get_val_count(
        self, nums: List[int], left_val_count: int, right_val_count: int, val: int
    ):
        # len(nums) - (left_val_count + right_val_count)
        count = nums.count(val)
        return count

    def solution(self, nums: List[int], val: int) -> int:
        """
        Remove all occurrences of val from nums in-place.

        Args:
            nums: List of integers to modify in-place
            val: Value to remove from the list

        Returns:
            k: Number of elements in nums which are not equal to val

        Note: The first k elements of nums should
              contain the elements which are not equal to val.
              The remaining elements of nums are not
              important as well as the size of nums.
        """
        # Your solution goes here
        right_pointer, left_pointer = len(nums) - 1, 0
        # should_move_back = False

        left_val_count = 0
        right_val_count = 0

        while right_pointer > left_pointer:
            # keep moving the left pointer till a val is found
            if nums[left_pointer] != val:
                left_pointer += 1
                continue
            # keep moving the right pointer till a non val is found
            if nums[right_pointer] == val:
                right_pointer -= 1
                right_val_count += 1
                continue
            self.swap(nums, right_pointer, left_pointer)
            left_val_count += 1

        return len(nums) - self.get_val_count(
            nums, left_val_count, right_val_count, val
        )
