# Sample Problem: Fibonacci Number

**Difficulty:** Easy (Demo/Tutorial Problem)  
**LeetCode Problem:** [#509 Fibonacci Number](https://leetcode.com/problems/fibonacci-number/)

> **Navigation:** [← Back to Problems List](../../../../../docs/study_plan/PROBLEMS.md) | [Study Plan](../../../../../docs/study_plan/STUDY_PLAN.md) | [Track Progress](../../../../../docs/study_plan/TRACKER.md)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Recursion`, `Dynamic Programming`, `Math`, `Memoization`

</details>

---

## 📚 About This Sample

This is a **demonstration problem** to show you the structure and workflow of solving LeetCode problems in this repository. Use this as a reference when solving other problems!

---

## Problem Description

The **Fibonacci numbers**, commonly denoted `F(n)`, form a sequence called the **Fibonacci sequence**, such that each number is the sum of the two preceding ones, starting from `0` and `1`. That is:

```
F(0) = 0
F(1) = 1
F(n) = F(n - 1) + F(n - 2), for n > 1
```

Given `n`, calculate `F(n)`.

---

## Examples

### Example 1:

```
Input: n = 2
Output: 1
Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1
```

### Example 2:

```
Input: n = 3
Output: 2
Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2
```

### Example 3:

```
Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1 = 3
```

### Example 4:

```
Input: n = 10
Output: 55
Explanation: The sequence is 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55
```

---

## Constraints

- `0 <= n <= 30`

---

## Hints

<details>
<summary>💡 Hint 1</summary>

The simplest approach is recursion based directly on the mathematical definition. But is it efficient?

</details>

<details>
<summary>💡 Hint 2</summary>

Notice that the naive recursive solution recalculates the same values many times. Can you store previously calculated results?

</details>

<details>
<summary>💡 Hint 3</summary>

You can solve this iteratively using only O(1) space by keeping track of just the last two values.

</details>

---

> **💡 Ready to learn the approaches?** Check out the [Solution Guide](guide.md) for detailed explanations, common mistakes, and implementation tips!

> **Navigation:** [← Back to Problems List](../../../../../docs/study_plan/PROBLEMS.md) | [Study Plan](../../../../../docs/study_plan/STUDY_PLAN.md) | [Track Progress](../../../../../docs/study_plan/TRACKER.md)
