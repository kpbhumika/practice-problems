# Remove Element

**Difficulty:** Easy  
**LeetCode Problem:** [#27 Remove Element](https://leetcode.com/problems/remove-element/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`Array`, `Two Pointers`

</details>

---

## Problem Description

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in `nums` **in-place**. The order of the elements may be changed. Then return the number of elements in `nums` which are not equal to `val`.

Consider the number of elements in `nums` which are not equal to `val` be `k`, to get accepted, you need to do the following things:

- Change the array `nums` such that the first `k` elements of `nums` contain the elements which are not equal to `val`. The remaining elements of `nums` are not important as well as the size of `nums`.
- Return `k`.

### Custom Judge:

The judge will test your solution with the following code:

```
int[] nums = [...]; // Input array
int val = ...; // Value to remove
int[] expectedNums = [...]; // The expected answer with correct length.
                            // It is sorted with no values equaling val.

int k = removeElement(nums, val); // Calls your implementation

assert k == expectedNums.length;
sort(nums, 0, k); // Sort the first k elements of nums
for (int i = 0; i < actualLength; i++) {
    assert nums[i] == expectedNums[i];
}
```

If all assertions pass, then your solution will be **accepted**.

---

## Examples

### Example 1:

```
Input: nums = [3,2,2,3], val = 3
Output: 2, nums = [2,2,_,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 2.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

### Example 2:

```
Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of nums containing 0, 0, 1, 3, and 4.
Note that the five elements can be returned in any order.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

---

## Constraints

- `0 <= nums.length <= 100`
- `0 <= nums[i] <= 50`
- `0 <= val <= 100`

---

## Follow-up

Try to solve this problem with O(1) extra space complexity and O(n) time complexity.

---

## Hints

<details>
<summary>💡 Hint 1</summary>

This problem requires modifying the array **in-place**. Think about using two pointers to keep track of different positions in the array.

</details>

<details>
<summary>💡 Hint 2</summary>

One pointer could track where to place the next valid element (elements not equal to `val`), while the other pointer iterates through the array.

</details>

<details>
<summary>💡 Hint 3</summary>

The **two-pointer technique** is perfect here! You can maintain one pointer for the current position to write valid elements, and another to scan through the array.

</details>

<details>
<summary>💡 Hint 4 (Algorithm Overview)</summary>

Initialize a write pointer at index 0. Iterate through the array with a read pointer. Whenever you find an element that's not equal to `val`, copy it to the write pointer position and increment the write pointer. The final value of the write pointer is your answer!

</details>

---

## Next Steps

- 📖 Try solving the problem on your own first!
- 💡 Use the hints above if you get stuck
- 📚 Check [guide.md](guide.md) for detailed approaches and solutions
- 🧪 Run tests: `pytest python/coding_practice_best_practices/practice_problems/remove_element/test.py -v`
