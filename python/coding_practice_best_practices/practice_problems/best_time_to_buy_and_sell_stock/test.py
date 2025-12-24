from .solution import BestTimeToBuyAndSellStock


class TestBestTimeToBuyAndSellStock:
    def setup_method(self):
        self.problem = BestTimeToBuyAndSellStock()

    def test_case_1(self):
        """Test case 1: Basic example with profit"""
        prices = [7, 1, 5, 3, 6, 4]
        result = self.problem.solution(prices)
        expected = 5  # Buy on day 2 (price=1), sell on day 5 (price=6)
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_2(self):
        """Test case 2: Decreasing prices, no profit possible"""
        prices = [7, 6, 4, 3, 1]
        result = self.problem.solution(prices)
        expected = 0  # No profit possible
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_3(self):
        """Test case 3: Single price"""
        prices = [5]
        result = self.problem.solution(prices)
        expected = 0  # Can't buy and sell on same day
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_4(self):
        """Test case 4: Two prices with profit"""
        prices = [1, 5]
        result = self.problem.solution(prices)
        expected = 4  # Buy at 1, sell at 5
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_5(self):
        """Test case 5: Profit at the end"""
        prices = [2, 4, 1, 7]
        result = self.problem.solution(prices)
        expected = 6  # Buy at 1, sell at 7
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_6(self):
        """Test case 6: All same price"""
        prices = [3, 3, 3, 3]
        result = self.problem.solution(prices)
        expected = 0  # No profit when all prices are same
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_7(self):
        """Test case 7: Maximum at end"""
        prices = [1, 2, 3, 4, 5]
        result = self.problem.solution(prices)
        expected = 4  # Buy at 1, sell at 5
        assert result == expected, f"Expected {expected}, but got {result}"

    def test_case_8(self):
        """Test case 8: Early peak then drop"""
        prices = [6, 3, 1, 2, 5, 4]
        result = self.problem.solution(prices)
        expected = 4  # Buy at 1, sell at 5
        assert result == expected, f"Expected {expected}, but got {result}"

