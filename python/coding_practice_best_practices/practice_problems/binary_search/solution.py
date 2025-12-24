"""
LeetCode Problem: Binary Search
Difficulty: Easy

Given an array of integers nums which is sorted in ascending order,
and an integer target, write a function to search target in nums.
If target exists, then return its index. Otherwise, return -1.
"""

from typing import List


class BinarySearch:
    def solution(self, nums: List[int], target: int) -> int:
        """
        Search for a target value in a sorted array.

        You must write an algorithm with O(log n) runtime complexity.

        Args:
            nums: A sorted array of integers in ascending order
            target: The target integer to search for

        Returns:
            The index of target if it exists in nums, otherwise -1

        Examples:
            >>> bs = BinarySearch()
            >>> bs.solution([-1,0,3,5,9,12], 9)
            4
            >>> bs.solution([-1,0,3,5,9,12], 2)
            -1
        """
        pass
