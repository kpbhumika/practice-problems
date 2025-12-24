# Best Time to Buy and Sell Stock - Solution Guide

**Difficulty:** Easy  
**LeetCode:** [#121 Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

---

## Approaches

### Approach 1: One Pass (Tracking Minimum) ⭐ Optimal
**Time Complexity:** O(n) | **Space Complexity:** O(1)

#### Intuition

The key insight is that to maximize profit, we want to:
1. Buy at the **lowest price** possible
2. Sell at the **highest price** after we buy

As we iterate through the prices, we can keep track of the minimum price we've seen so far. For each day, we calculate what our profit would be if we sold on that day (current price - minimum price seen so far). We keep updating our maximum profit as we go.

#### Algorithm

1. Initialize `min_price` to infinity (or first price) and `max_profit` to 0
2. For each price in the array:
   - If this price is lower than `min_price`, update `min_price`
   - Calculate potential profit: `current_price - min_price`
   - If this potential profit is greater than `max_profit`, update `max_profit`
3. Return `max_profit`

#### Implementation

```python
from typing import List

class BestTimeToBuyAndSellStock:
    def solution(self, prices: List[int]) -> int:
        if not prices or len(prices) < 2:
            return 0
        
        min_price = float('inf')
        max_profit = 0
        
        for price in prices:
            # Update minimum price if we found a lower one
            if price < min_price:
                min_price = price
            # Calculate profit if we sell at current price
            elif price - min_price > max_profit:
                max_profit = price - min_price
        
        return max_profit
```

#### Complexity Analysis

- **Time Complexity:** O(n) where n is the length of prices array
  - We make a single pass through the array
  - Each operation inside the loop is O(1)

- **Space Complexity:** O(1)
  - We only use two variables (`min_price` and `max_profit`)
  - No extra data structures that scale with input size

#### Visual Example

Let's trace through `prices = [7, 1, 5, 3, 6, 4]`:

```
Day | Price | Min Price | Profit (Price - Min) | Max Profit
----|-------|-----------|---------------------|------------
 0  |   7   |     7     |        0            |     0
 1  |   1   |     1     |        0            |     0
 2  |   5   |     1     |        4            |     4
 3  |   3   |     1     |        2            |     4
 4  |   6   |     1     |        5            |     5  ← Answer
 5  |   4   |     1     |        3            |     5
```

**Explanation:**
- Day 0: First price is 7, set as min_price
- Day 1: Found new minimum at 1, update min_price
- Day 2: Selling at 5 would give profit of 4 (5-1)
- Day 3: Selling at 3 would give profit of 2 (worse than 4)
- Day 4: Selling at 6 would give profit of 5 (6-1) ← Best profit!
- Day 5: Selling at 4 would give profit of 3 (worse than 5)

#### Pros and Cons

✅ **Pros:**
- Optimal time and space complexity
- Single pass through the array
- Easy to understand and implement
- Handles edge cases naturally

❌ **Cons:**
- Doesn't tell you which days to buy/sell (only the profit)
- If you need the actual days, requires slight modification

---

### Approach 2: Brute Force (Check All Pairs)
**Time Complexity:** O(n²) | **Space Complexity:** O(1)

#### Intuition

Check every possible buy-sell pair where buy day comes before sell day. Calculate the profit for each pair and keep track of the maximum.

#### Algorithm

1. For each day i (potential buy day):
   - For each day j after i (potential sell day):
     - Calculate profit: `prices[j] - prices[i]`
     - Update max_profit if this is better
2. Return max_profit

#### Implementation

```python
from typing import List

class BestTimeToBuyAndSellStock:
    def solution(self, prices: List[int]) -> int:
        max_profit = 0
        n = len(prices)
        
        for i in range(n):
            for j in range(i + 1, n):
                profit = prices[j] - prices[i]
                max_profit = max(max_profit, profit)
        
        return max_profit
```

#### Complexity Analysis

- **Time Complexity:** O(n²)
  - Nested loops: for each element, we check all elements after it
  - Total comparisons: n + (n-1) + (n-2) + ... + 1 = n(n-1)/2

- **Space Complexity:** O(1)
  - Only using a constant amount of extra space

#### Visual Example

For `prices = [7, 1, 5, 3, 6, 4]`:

```
All possible buy-sell pairs:
Buy@7: sell@1(-6), sell@5(-2), sell@3(-4), sell@6(-1), sell@4(-3)
Buy@1: sell@5(+4), sell@3(+2), sell@6(+5), sell@4(+3)  ← Max: 5
Buy@5: sell@3(-2), sell@6(+1), sell@4(-1)
Buy@3: sell@6(+3), sell@4(+1)
Buy@6: sell@4(-2)
```

Maximum profit = 5 (buy at 1, sell at 6)

#### Pros and Cons

✅ **Pros:**
- Very straightforward and intuitive
- Easy to modify to return actual buy/sell days
- No complex logic

❌ **Cons:**
- Too slow for large inputs (n² complexity)
- Will timeout on LeetCode for large test cases
- Not practical for real-world applications

---

### Approach 3: Dynamic Programming (Kadane's Algorithm Variant)
**Time Complexity:** O(n) | **Space Complexity:** O(1)

#### Intuition

This problem can be viewed as finding the maximum sum of a subarray where the elements are the differences between consecutive prices. We're looking for the maximum gain from buying and selling.

Transform the problem: instead of thinking about absolute prices, think about the **daily changes** in price. We want to find the maximum sum of consecutive positive changes.

#### Algorithm

1. Convert prices to daily changes: `changes[i] = prices[i+1] - prices[i]`
2. Find maximum subarray sum in changes (Kadane's algorithm)
3. Return the maximum sum (this is our max profit)

#### Implementation

```python
from typing import List

class BestTimeToBuyAndSellStock:
    def solution(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0
        
        max_profit = 0
        current_profit = 0
        
        # Process price changes (differences between consecutive days)
        for i in range(1, len(prices)):
            price_change = prices[i] - prices[i-1]
            # Kadane's algorithm: keep adding to current sum or start fresh
            current_profit = max(0, current_profit + price_change)
            max_profit = max(max_profit, current_profit)
        
        return max_profit
```

#### Complexity Analysis

- **Time Complexity:** O(n)
  - Single pass through the array
  
- **Space Complexity:** O(1)
  - Only tracking current and maximum profit

#### Visual Example

For `prices = [7, 1, 5, 3, 6, 4]`:

```
Day | Price | Change | Current Profit | Max Profit
----|-------|--------|----------------|------------
 0  |   7   |   -    |       0        |     0
 1  |   1   |   -6   |       0        |     0  (reset to 0)
 2  |   5   |   +4   |       4        |     4
 3  |   3   |   -2   |       2        |     4
 4  |   6   |   +3   |       5        |     5
 5  |   4   |   -2   |       3        |     5
```

---

## Common Mistakes

❌ **Mistake 1: Trying to sell before buying**
```python
# Wrong: selling at higher index before lower index
profit = prices[0] - prices[3]  # Can't sell before you buy!
```

✅ **Correct: Buy must come before sell**
```python
# Right: buy at lower index, sell at higher index
if j > i:
    profit = prices[j] - prices[i]
```

❌ **Mistake 2: Not handling the case where profit is negative**
```python
# Wrong: could return negative profit
return prices[-1] - prices[0]  # What if last < first?
```

✅ **Correct: Return 0 if no profit possible**
```python
# Right: max_profit starts at 0 and only increases
max_profit = max(0, profit)
```

❌ **Mistake 3: Using too much space**
```python
# Wrong: Creating array of all differences
differences = [prices[i+1] - prices[i] for i in range(len(prices)-1)]
```

✅ **Correct: Process differences on the fly**
```python
# Right: Calculate differences in-place without extra array
for i in range(1, len(prices)):
    change = prices[i] - prices[i-1]
```

---

## Pattern Recognition

This problem teaches important patterns:

### 1. **Single Pass Tracking Pattern**
Keep track of important values (like minimum) as you iterate once through the array.

**Similar Problems:**
- [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)
- [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)
- [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)

### 2. **Greedy Choice Pattern**
At each step, make the locally optimal choice (track minimum, calculate profit).

**Similar Problems:**
- [122. Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/)
- [55. Jump Game](https://leetcode.com/problems/jump-game/)
- [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/)

### 3. **State Machine / DP Pattern**
Can be modeled as states (holding stock vs not holding stock).

**Similar Problems:**
- [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)
- [714. Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)

---

## Edge Cases

Test your solution with these edge cases:

1. **Empty or single element**: `prices = []` or `prices = [5]`
   - Expected: `0` (can't complete a transaction)

2. **Decreasing prices**: `prices = [5, 4, 3, 2, 1]`
   - Expected: `0` (no profit possible)

3. **Increasing prices**: `prices = [1, 2, 3, 4, 5]`
   - Expected: `4` (buy at 1, sell at 5)

4. **All same prices**: `prices = [3, 3, 3, 3]`
   - Expected: `0` (no profit when prices don't change)

5. **Large numbers**: `prices = [10000, 1, 10000]`
   - Expected: `9999` (handles large differences)

6. **V-shaped**: `prices = [10, 5, 1, 5, 10]`
   - Expected: `9` (buy at 1, sell at 10)

---

## Testing

Run the tests to verify your solution:

```bash
pytest python/coding_practice_best_practices/practice_problems/best_time_to_buy_and_sell_stock/test.py -v
```

For debugging a specific test:

```bash
pytest python/coding_practice_best_practices/practice_problems/best_time_to_buy_and_sell_stock/test.py::TestBestTimeToBuyAndSellStock::test_case_1 -v
```

---

## Related Topics

### Concepts to Study:
- **Greedy Algorithms**: Making locally optimal choices
- **Dynamic Programming**: Building solutions from subproblems (Kadane's algorithm)
- **Single Pass Algorithms**: Optimizing to O(n) time
- **State Machines**: Modeling buy/hold/sell states

### Practice Problems:
1. [122. Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) - Multiple transactions
2. [123. Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) - At most 2 transactions
3. [188. Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) - At most k transactions
4. [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) - Similar pattern
5. [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) - With cooldown period

---

## Key Takeaways

1. ✅ **Think about what information you need to track**: Often a single variable (like min_price) is enough
2. ✅ **Consider transforming the problem**: Converting to price differences can reveal patterns
3. ✅ **One pass is often enough**: You don't always need to revisit elements
4. ✅ **Greedy approach works here**: Tracking the minimum and calculating profit on the fly is optimal
5. ✅ **O(1) space is achievable**: Don't create unnecessary arrays or data structures

---

**Remember:** This is a fundamental problem that appears in many variations. Understanding the core pattern of tracking a running minimum/maximum while calculating optimal values will help you solve many similar problems!

