# Merge Sorted Array

**Difficulty:** Easy  
**LeetCode Problem:** [#88 Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Array`, `Two Pointers`, `Sorting`

</details>

---

## Problem Description

You are given two integer arrays `nums1` and `nums2`, sorted in **non-decreasing order**, and two integers `m` and `n`, representing the number of elements in `nums1` and `nums2` respectively.

**Merge** `nums1` and `nums2` into a single array sorted in **non-decreasing order**.

The final sorted array should not be returned by the function, but instead be **stored inside the array `nums1`**. To accommodate this, `nums1` has a length of `m + n`, where the first `m` elements denote the elements that should be merged, and the last `n` elements are set to `0` and should be ignored. `nums2` has a length of `n`.

---

## Examples

### Example 1:

```
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]
Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.
```

### Example 2:

```
Input: nums1 = [1], m = 1, nums2 = [], n = 0
Output: [1]
Explanation: The arrays we are merging are [1] and [].
The result of the merge is [1].
```

### Example 3:

```
Input: nums1 = [0], m = 0, nums2 = [1], n = 1
Output: [1]
Explanation: The arrays we are merging are [] and [1].
The result of the merge is [1].
Note that because m = 0, there are no elements in nums1. The 0 is only there to ensure the merge result can fit in nums1.
```

---

## Constraints

- `nums1.length == m + n`
- `nums2.length == n`
- `0 <= m, n <= 200`
- `1 <= m + n <= 200`
- `-10^9 <= nums1[i], nums2[j] <= 10^9`

---

## Follow-up

Can you come up with an algorithm that runs in `O(m + n)` time?

---

## Hints

<details>
<summary>💡 Hint 1</summary>

You need to merge two sorted arrays **in-place** into `nums1`. Think about where you should start filling in the merged elements - from the beginning or the end?

</details>

<details>
<summary>💡 Hint 2</summary>

If you start from the beginning, you'll need to shift elements, which is inefficient. What if you work **backwards** from the end of the array instead?

</details>

<details>
<summary>💡 Hint 3</summary>

Use **three pointers**: one for the current position in the original `nums1` (at index `m-1`), one for `nums2` (at index `n-1`), and one for the position to fill in `nums1` (at index `m+n-1`).

</details>

<details>
<summary>💡 Hint 4 (Algorithm Overview)</summary>

Start from the end of both arrays. Compare `nums1[m-1]` and `nums2[n-1]`, place the larger one at `nums1[m+n-1]`, and move the corresponding pointer backward. Repeat until all elements are merged!

</details>

---

## Next Steps

- 📖 Try solving the problem on your own first!
- 💡 Use the hints above if you get stuck
- 📚 Check [guide.md](guide.md) for detailed approaches and solutions
- 🧪 Run tests: `pytest python/coding_practice_best_practices/practice_problems/merge_sorted_array/test.py -v`
