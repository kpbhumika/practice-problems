# Binary Search

**Difficulty:** Easy  
**LeetCode Problem:** [#704 Binary Search](https://leetcode.com/problems/binary-search/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Array`, `Binary Search`

</details>

---

## Problem Description

Given an array of integers `nums` which is **sorted in ascending order**, and an integer `target`, write a function to search `target` in `nums`. If `target` exists, then return its index. Otherwise, return `-1`.

You must write an algorithm with **O(log n)** runtime complexity.

---

## Examples

### Example 1:

```
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4
```

### Example 2:

```
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1
```

---

## Constraints

- `1 <= nums.length <= 10^4`
- `-10^4 < nums[i], target < 10^4`
- All the integers in `nums` are **unique**
- `nums` is sorted in **ascending order**

---

## Hints

<details>
<summary>💡 Hint 1</summary>

The array is already sorted! This is a huge hint about what algorithm to use. What's the most efficient way to search in a sorted array?

</details>

<details>
<summary>💡 Hint 2</summary>

Instead of checking every element one by one (linear search), can you eliminate half of the remaining elements with each comparison?

</details>

<details>
<summary>💡 Hint 3</summary>

Start by checking the middle element. If your target is greater than the middle, you know it must be in the right half. If it's smaller, it must be in the left half. Keep narrowing down the search space.

</details>

<details>
<summary>💡 Hint 4</summary>

Be careful with your boundary conditions! Think about what happens when `left` and `right` pointers meet, and how to calculate the middle index to avoid integer overflow.

</details>

---

## Next Steps

1. 📖 Try to solve it on your own first using the hints above
2. ⚡ Run the tests: `pytest practice_problems/binary_search/test.py -v`
3. 💡 If you're stuck or want to see different approaches, check out the [Solution Guide](guide.md)

---

**Good luck! 🚀**


