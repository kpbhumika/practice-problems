"""
LeetCode Problem #9: Palindrome Number
Difficulty: Easy

Given an integer x, return true if x is a palindrome, and false otherwise.

A palindrome number reads the same backward as forward.

Examples:
    Example 1:
        Input: x = 121
        Output: True
        Explanation: 121 reads as 121 from left to right and from right to left.

    Example 2:
        Input: x = -121
        Output: False
        Explanation: From left to right, it reads -121.
        From right to left, it becomes 121-.
        Therefore it is not a palindrome.

    Example 3:
        Input: x = 10
        Output: False
        Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

Constraints:
    * -2^31 <= x <= 2^31 - 1

Follow up: Could you solve it without converting the integer to a string?
"""


class PalindromeNumber:
    def is_palindrome(self, x: int) -> bool:
        """
        Determine if an integer is a palindrome.

        Args:
            x: An integer to check

        Returns:
            True if x is a palindrome, False otherwise
        """
        x_str = str(x)
        index = 0
        while index <= len(x_str) / 2:
            if x_str[index] != x_str[len(x_str) - index - 1]:
                return False
            return True
            index += 1
        pass
