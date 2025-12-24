from .solution import ValidParentheses


class TestValidParentheses:
    def setup_method(self):
        self.problem = ValidParentheses()

    def test_case_1(self):
        """Test case 1: Simple valid parentheses"""
        s = "()"
        result = self.problem.solution(s)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_2(self):
        """Test case 2: Multiple types of brackets - valid"""
        s = "()[]{}"
        result = self.problem.solution(s)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_3(self):
        """Test case 3: Mismatched brackets"""
        s = "(]"
        result = self.problem.solution(s)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_4(self):
        """Test case 4: Nested valid brackets"""
        s = "([{}])"
        result = self.problem.solution(s)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_5(self):
        """Test case 5: Wrong closing order"""
        s = "([)]"
        result = self.problem.solution(s)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_6(self):
        """Test case 6: Only opening brackets"""
        s = "((("
        result = self.problem.solution(s)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_7(self):
        """Test case 7: Only closing brackets"""
        s = ")))"
        result = self.problem.solution(s)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_8(self):
        """Test case 8: Empty string"""
        s = ""
        result = self.problem.solution(s)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"
