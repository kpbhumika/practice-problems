"""
LeetCode Problem: Merge Sorted Array
Difficulty: Easy

You are given two integer arrays nums1 and nums2, sorted in non-decreasing order,
and two integers m and n, representing the number of elements in nums1 and nums2 respectively.

Merge nums1 and nums2 into a single array sorted in non-decreasing order.

The final sorted array should not be returned by the function, but instead be stored
inside the array nums1. To accommodate this, nums1 has a length of m + n, where the
first m elements denote the elements that should be merged, and the last n elements
are set to 0 and should be ignored. nums2 has a length of n.
"""

from typing import List


class MergeSortedArray:
    def solution(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Merge nums2 into nums1 as one sorted array.

        This function modifies nums1 in-place and does not return anything.

        Args:
            nums1: First sorted array with length m + n, where last n elements are 0
            m: Number of initialized elements in nums1
            nums2: Second sorted array with length n
            n: Number of elements in nums2

        Returns:
            None: The result is stored in nums1 in-place

        Note:
            - Do not return anything, modify nums1 in-place instead
            - The arrays nums1 and nums2 are sorted in non-decreasing order
            - You may assume nums1 has enough space to hold additional elements from nums2
        """
        rp1 = m - 1
        wp = m + n - 1

        rp2 = n - 1

        while rp1 >= 0 and rp2 >= 0:
            # check whether r2>r1
            #    if yes, put r2 on write. Also decrement r2
            #    if not, put r1 on write. Also decrement r1
            #    after every write, move the write pointer to left
            if nums1[rp1] <= nums2[rp2]:
                nums1[wp] = nums2[rp2]
                rp2 -= 1
            else:
                nums1[wp] = nums1[rp1]
                rp1 -= 1
            wp -= 1

        # if the rp2 didn't reach the end, just overwrite nums1
        while rp2 >= 0:
            nums1[wp] = nums2[rp2]
            wp -= 1
            rp2 -= 1
