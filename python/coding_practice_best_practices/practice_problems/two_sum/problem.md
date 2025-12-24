# Two Sum

**Difficulty:** Easy  
**LeetCode Problem:** [#1 Two Sum](https://leetcode.com/problems/two-sum/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Array`, `Hash Table`

</details>

---

## Problem Description

Given an array of integers `nums` and an integer `target`, return **indices** of the two numbers such that they add up to `target`.

You may assume that each input would have **exactly one solution**, and you may not use the same element twice.

You can return the answer in any order.

---

## Examples

### Example 1:

```
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
```

### Example 2:

```
Input: nums = [3,2,4], target = 6
Output: [1,2]
Explanation: nums[1] + nums[2] == 6, so we return [1, 2].
```

### Example 3:

```
Input: nums = [3,3], target = 6
Output: [0,1]
Explanation: nums[0] + nums[1] == 6, so we return [0, 1].
```

---

## Constraints

- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- **Only one valid answer exists**

---

## Follow-up

Can you come up with an algorithm that is less than O(n²) time complexity?

---

## Hints

<details>
<summary>💡 Hint 1</summary>

What if you could check if the complement (target - current number) exists in the array instantly?

</details>

<details>
<summary>💡 Hint 2</summary>

Think about using a data structure that allows O(1) lookup time. What data structure provides constant-time lookups?

</details>

<details>
<summary>💡 Hint 3</summary>

You can solve this in a single pass through the array. As you iterate, store what you've seen so far in a hash map.

</details>
