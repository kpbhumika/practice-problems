# Best Time to Buy and Sell Stock

**Difficulty:** Easy  
**LeetCode Problem:** [#121 Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Array`, `Dynamic Programming`

</details>

---

## Problem Description

You are given an array `prices` where `prices[i]` is the price of a given stock on the `i-th` day.

You want to maximize your profit by choosing a **single day** to buy one stock and choosing a **different day in the future** to sell that stock.

Return the **maximum profit** you can achieve from this transaction. If you cannot achieve any profit, return `0`.

**Important constraints:**
- You must buy before you sell (you can't sell before buying)
- You can only complete **one transaction** (i.e., buy once and sell once)

---

## Examples

### Example 1:

```
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
```

### Example 2:

```
Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.
```

### Example 3:

```
Input: prices = [2,4,1,7]
Output: 6
Explanation: Buy on day 3 (price = 1) and sell on day 4 (price = 7), profit = 7-1 = 6.
```

---

## Constraints

- `1 <= prices.length <= 10^5`
- `0 <= prices[i] <= 10^4`

---

## Follow-up

Can you solve this problem with `O(n)` time complexity and `O(1)` space complexity?

---

## Hints

<details>
<summary>💡 Hint 1</summary>

Think about what information you need to track as you iterate through the prices. What would help you calculate the maximum profit at each step?

</details>

<details>
<summary>💡 Hint 2</summary>

At any given day, you have two choices: either you've already bought the stock at some earlier minimum price, or you're looking for the best day to sell. What's the key piece of information you need to remember?

</details>

<details>
<summary>💡 Hint 3</summary>

Consider keeping track of the lowest price you've seen so far as you iterate through the array. For each price, you can calculate what the profit would be if you sold at that price.

</details>

<details>
<summary>💡 Hint 4</summary>

You only need to make one pass through the array! As you go through each day:
- Update the minimum price seen so far
- Calculate the potential profit if you sold today (current price - minimum price)
- Keep track of the maximum profit encountered

This approach gives you O(n) time and O(1) space!

</details>

---

## Next Steps

- 📖 Try solving the problem on your own first!
- 💡 Use the hints above if you get stuck
- 📚 Check [guide.md](guide.md) for detailed approaches and solutions
- 🧪 Run tests: `pytest python/coding_practice_best_practices/practice_problems/best_time_to_buy_and_sell_stock/test.py -v`

