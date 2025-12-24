# Remove Element - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Two Pointers (One Pass) ⭐ Optimal

**Intuition:**  
Since we need to remove elements in-place and don't care about the order of remaining elements or what's beyond the first `k` elements, we can use a write pointer to track where the next valid element should go.

**Algorithm:**
1. Initialize a write pointer `k = 0` to track the position for valid elements
2. Iterate through the array with index `i`:
   - If `nums[i] != val`, copy it to `nums[k]` and increment `k`
   - If `nums[i] == val`, skip it (don't increment `k`)
3. Return `k` (the number of valid elements)

**Implementation:**

```python
def removeElement(nums: List[int], val: int) -> int:
    k = 0
    for i in range(len(nums)):
        if nums[i] != val:
            nums[k] = nums[i]
            k += 1
    return k
```

**Time Complexity:** O(n)  
- Single pass through the array

**Space Complexity:** O(1)  
- Only using a few pointers

**Visual Example:**

```
nums = [3, 2, 2, 3], val = 3

Initial: [3, 2, 2, 3], k=0
         ^
         i,k

Step 1: nums[0]=3 (skip it), k stays 0
        [3, 2, 2, 3], k=0
            ^
            i

Step 2: nums[1]=2 (keep it), nums[0]=2, k=1
        [2, 2, 2, 3], k=1
               ^
               i

Step 3: nums[2]=2 (keep it), nums[1]=2, k=2
        [2, 2, 2, 3], k=2
                  ^
                  i

Step 4: nums[3]=3 (skip it), k stays 2
        [2, 2, 2, 3], k=2
                     ^
                     i (done)

Result: k=2, first 2 elements are [2, 2]
```

**Pros:** Simple, efficient, single pass  
**Cons:** May perform unnecessary assignments when `val` is rare

---

### Approach 2: Two Pointers (From Both Ends) - Optimized for Few Removals

**Intuition:**  
If elements to remove are rare, we can optimize by using two pointers from both ends. This minimizes the number of copies.

**Algorithm:**
1. Use left pointer starting at 0 and right pointer at `len(nums) - 1`
2. While `left <= right`:
   - If `nums[left] == val`, swap it with `nums[right]` and decrement `right`
   - Otherwise, increment `left`
3. Return `left` as the count of valid elements

**Implementation:**

```python
def removeElement(nums: List[int], val: int) -> int:
    left = 0
    right = len(nums) - 1
    
    while left <= right:
        if nums[left] == val:
            nums[left] = nums[right]
            right -= 1
        else:
            left += 1
    
    return left
```

**Time Complexity:** O(n)  
- Each element is examined at most once

**Space Complexity:** O(1)  
- Only using two pointers

**When to Use:**  
This approach is particularly efficient when the number of elements to remove is small, as it reduces the number of assignment operations.

**Visual Example:**

```
nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2

Initial: [0, 1, 2, 2, 3, 0, 4, 2]
          L                    R

Step 1: 0 != 2, move left
        [0, 1, 2, 2, 3, 0, 4, 2]
             L                R

Step 2: 1 != 2, move left
        [0, 1, 2, 2, 3, 0, 4, 2]
                L             R

Step 3: 2 == 2, swap with right
        [0, 1, 2, 2, 3, 0, 4, 2]
                L          R

Step 4: 2 == 2, swap with right
        [0, 1, 4, 2, 3, 0, 2, 2]
                L       R

Step 5: 4 != 2, move left
        [0, 1, 4, 0, 3, 2, 2, 2]
                   L    R

And so on...
Result: First 5 elements contain valid values
```

**Pros:** Fewer assignments when few elements to remove  
**Cons:** Order of elements may change (but problem allows this)

---

## Common Mistakes to Avoid

1. **Modifying array while iterating incorrectly**
   - ❌ Wrong: Trying to remove elements and change array size
   - ✅ Correct: Overwrite elements in-place, don't resize

2. **Not handling edge cases**
   - ❌ Wrong: Not checking for empty array or all elements equal to val
   - ✅ Correct: Algorithm naturally handles these cases

3. **Returning wrong value**
   - ❌ Wrong: Returning the array or modified array
   - ✅ Correct: Return `k`, the count of valid elements

4. **Caring about elements beyond k**
   - ❌ Wrong: Trying to clean up or sort elements after position k
   - ✅ Correct: Problem states these don't matter

---

## Pattern Recognition

This problem teaches the **Two Pointers** pattern for **in-place array modification**:

### Key Concepts:
- **Read Pointer:** Iterates through the array
- **Write Pointer:** Tracks where to place valid elements
- **In-Place:** Elements are overwritten without using extra space
- **Order Flexibility:** Problem allows changing element order

### Similar Problems:
- [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) - Nearly identical pattern
- [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) - Move specific value to end
- [80. Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) - Allow some duplicates
- [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) - Two pointers from ends

---

## Testing Your Solution

```bash
# Run all tests
pytest python/coding_practice_best_practices/practice_problems/remove_element/test.py -v

# Run with verbose output
pytest python/coding_practice_best_practices/practice_problems/remove_element/test.py -vv
```

Or use the VS Code debugger with the "Run: Current Problem" configuration!

---

## Edge Cases to Consider

- **Empty array:** `nums = [], val = 0` → return 0
- **No matches:** `nums = [1, 2, 3], val = 4` → return 3
- **All matches:** `nums = [2, 2, 2], val = 2` → return 0
- **Single element match:** `nums = [1], val = 1` → return 0
- **Single element no match:** `nums = [1], val = 2` → return 1

---

## Performance Comparison

| Approach | Time | Space | Assignments | Best For |
|----------|------|-------|-------------|----------|
| Approach 1 (One Pass) | O(n) | O(1) | Up to n | General case |
| Approach 2 (Both Ends) | O(n) | O(1) | Minimized | Few removals |

---

## Related Topics

- **Two Pointers:** Using multiple pointers to traverse data structures
- **In-Place Algorithms:** Modifying data without extra space
- **Array Manipulation:** Understanding array operations and constraints
- **Space Optimization:** Minimizing space complexity

---

**Next Problem:** After mastering this, try [Merge Sorted Array](../merge_sorted_array/problem.md) which uses a similar but more complex two-pointer technique!

