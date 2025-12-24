# Merge Two Sorted Lists

**Difficulty:** Easy  
**LeetCode Problem:** [#21 Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Linked List`, `Recursion`

</details>

---

## Problem Description

You are given the heads of two sorted linked lists `list1` and `list2`.

Merge the two lists into one **sorted** list. The list should be made by splicing together the nodes of the first two lists.

Return the head of the merged linked list.

---

## Examples

### Example 1:

```
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
Explanation: The merged list is sorted and contains all elements from both lists.
```

### Example 2:

```
Input: list1 = [], list2 = []
Output: []
Explanation: Both lists are empty, so the result is empty.
```

### Example 3:

```
Input: list1 = [], list2 = [0]
Output: [0]
Explanation: One list is empty, so we return the other list.
```

---

## Constraints

- The number of nodes in both lists is in the range `[0, 50]`.
- `-100 <= Node.val <= 100`
- Both `list1` and `list2` are sorted in **non-decreasing** order.

---

## Hints

<details>
<summary>💡 Hint 1</summary>

What happens when one of the lists is empty? Can you handle this as a base case?

</details>

<details>
<summary>💡 Hint 2</summary>

At each step, you need to choose which node should come next in the merged list. How can you decide which node to pick between the two current nodes?

</details>

<details>
<summary>💡 Hint 3</summary>

Consider using a dummy node to simplify handling the head of the result list. This avoids special cases when building the merged list.

</details>

<details>
<summary>💡 Hint 4</summary>

You can solve this problem both iteratively and recursively. The recursive approach can be elegant - think about what a merge function should do: pick the smaller node and merge the rest.

</details>

---

## Next Steps

1. Try implementing your solution in `solution.py`
2. Run the tests to check your implementation:
   ```bash
   pytest python/coding_practice_best_practices/practice_problems/merge_two_sorted_lists/test.py -v
   ```
3. If you get stuck or want to see different approaches, check out `guide.md`

