"""
LeetCode Problem: Two Sum
Difficulty: Easy

Given an array of integers nums and an integer target,
return indices of the two numbers such that they add up to target.
"""

from typing import List


class TwoSum:
    def solution(self, nums: List[int], target: int) -> List[int]:
        """
        Your solution goes here.
        """
        # step1: let's build a set for the numbers available.
        available_nums = {}
        for i in range(len(nums)):
            num = nums[i]
            if num in available_nums and num * 2 == target:
                return [available_nums[num], i]
            available_nums.update({num: i})

        # step 2: iterate over the array and find out whether the required
        # compliment exists

        for num in nums:
            compliment = target - num
            if compliment in available_nums:
                if available_nums[compliment] == available_nums[num]:
                    continue
                return [available_nums[num], available_nums[compliment]]

        return []
