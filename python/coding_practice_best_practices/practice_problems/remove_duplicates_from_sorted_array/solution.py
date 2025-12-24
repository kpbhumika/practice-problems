"""
LeetCode Problem: Remove Duplicates from Sorted Array
Difficulty: Easy

Given an integer array nums sorted in non-decreasing order,
remove the duplicates
in-place such that each unique element appears only once. The relative order of
the elements should be kept the same.
"""

from typing import List


class RemoveDuplicatesFromSortedArray:
    def solution(self, nums: List[int]) -> int:
        """
        Remove duplicates from sorted array in-place.

        Args:
            nums: A sorted list of integers (sorted in non-decreasing order)

        Returns:
            k: The number of unique elements in the array

        Note:
            The first k elements of nums should contain the unique elements
            in the order they were present in nums initially.
            The remaining elements of nums are not important.
        """
        # Your solution goes here
        back_pointer, front_pointer = 0, 1
        while back_pointer < len(nums) and front_pointer < len(nums):
            back = nums[back_pointer]
            front = nums[front_pointer]
            if not back == front:
                back_pointer += 1
                nums[back_pointer] = nums[front_pointer]
            front_pointer += 1
        return back_pointer + 1
