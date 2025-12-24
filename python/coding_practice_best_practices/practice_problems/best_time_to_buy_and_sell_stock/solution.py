"""
LeetCode Problem: Best Time to Buy and Sell Stock
Difficulty: Easy

You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock
and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction.
If you cannot achieve any profit, return 0.
"""

from typing import List


class BestTimeToBuyAndSellStock:
    def solution(self, prices: List[int]) -> int:
        """
        Find the maximum profit from buying and selling stock once.

        Args:
            prices: List of stock prices where prices[i] is the price on day i

        Returns:
            The maximum profit achievable. Returns 0 if no profit is possible.

        Note:
            - You must buy before you sell (buy day < sell day)
            - You can only complete one transaction (one buy + one sell)
        """
        # remember the minimum price seen
        # keep going:
        #   find the max Gains and also update the min price
        min_price_seen = prices[0]
        max_profit = 0
        pointer = 0
        while pointer < len(prices):
            price = prices[pointer]
            if price < min_price_seen:
                min_price_seen = price
            profit = price - min_price_seen
            if profit > max_profit:
                max_profit = profit
            pointer += 1
        return max_profit
