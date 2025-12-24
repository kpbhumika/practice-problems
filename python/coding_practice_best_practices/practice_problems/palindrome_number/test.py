from .solution import PalindromeNumber


class TestPalindromeNumber:
    def setup_method(self):
        self.problem = PalindromeNumber()

    def test_case_1_positive_palindrome(self):
        """Test case 1: Simple positive palindrome"""
        result = self.problem.is_palindrome(121)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_2_negative_number(self):
        """Test case 2: Negative numbers are not palindromes"""
        result = self.problem.is_palindrome(-121)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_3_trailing_zero(self):
        """Test case 3: Number with trailing zero"""
        result = self.problem.is_palindrome(10)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_4_single_digit(self):
        """Test case 4: Single digit is a palindrome"""
        result = self.problem.is_palindrome(7)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_5_zero(self):
        """Test case 5: Zero is a palindrome"""
        result = self.problem.is_palindrome(0)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_6_large_palindrome(self):
        """Test case 6: Large palindrome number"""
        result = self.problem.is_palindrome(12321)
        expected = True
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_7_not_palindrome(self):
        """Test case 7: Not a palindrome"""
        result = self.problem.is_palindrome(123)
        expected = False
        assert result == expected, f"Expected {expected}, but got {result}"
