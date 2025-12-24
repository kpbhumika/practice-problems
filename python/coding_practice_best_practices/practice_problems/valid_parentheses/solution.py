"""
LeetCode Problem: Valid Parentheses
Difficulty: Easy

Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.
"""

OPEN_BRACES = ["(", "[", "{"]
CLOSING_BRACES = {
    "(": ")",
    "[": "]",
    "{": "}",
}


def get_closing_brace(open_brace):
    return CLOSING_BRACES[open_brace]


class ValidParentheses:
    def is_valid_using_stack(self, s: str) -> bool:
        # keep adding the opening braces to stack. Keep popping as we encounter closing.
        stack = []
        for brace in s:
            if brace in OPEN_BRACES:
                stack.append(brace)
                continue
            if len(stack) == 0:
                return False
            existing_brace = stack.pop()
            if get_closing_brace(existing_brace) != brace:
                return False
        return len(stack) == 0

    def solution(self, s: str) -> bool:
        """
        Determine if the input string has valid parentheses.

        Args:
            s: String containing only the characters '(', ')', '{', '}', '[', ']'

        Returns:
            bool: True if the string is valid, False otherwise

        Examples:
            >>> vp = ValidParentheses()
            >>> vp.solution("()")
            True
            >>> vp.solution("()[]{}")
            True
            >>> vp.solution("(]")
            False
        """
        return self.is_valid_using_stack(s)
