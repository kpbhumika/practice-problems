# Merge Sorted Array - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Three Pointers (Backwards) ⭐ Optimal

**Intuition:**  
The key insight is to merge the arrays **from the end backwards** instead of from the beginning forward. Since `nums1` has extra space at the end, we can fill it from right to left without overwriting any unprocessed elements.

**Algorithm:**
1. Initialize three pointers:
   - `p1 = m - 1`: points to the last valid element in nums1
   - `p2 = n - 1`: points to the last element in nums2
   - `p = m + n - 1`: points to the last position in nums1
   
2. While both `p1 >= 0` and `p2 >= 0`:
   - If `nums1[p1] > nums2[p2]`:
     - Place `nums1[p1]` at `nums1[p]`
     - Decrement `p1` and `p`
   - Otherwise:
     - Place `nums2[p2]` at `nums1[p]`
     - Decrement `p2` and `p`
     
3. If any elements remain in `nums2` (when `p2 >= 0`):
   - Copy remaining elements from `nums2` to `nums1`
   
4. If elements remain in `nums1`, they're already in the correct position!

**Implementation:**

```python
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    # Start from the end
    p1 = m - 1  # Last element in nums1's initial part
    p2 = n - 1  # Last element in nums2
    p = m + n - 1  # Last position in nums1
    
    # Merge from the end
    while p1 >= 0 and p2 >= 0:
        if nums1[p1] > nums2[p2]:
            nums1[p] = nums1[p1]
            p1 -= 1
        else:
            nums1[p] = nums2[p2]
            p2 -= 1
        p -= 1
    
    # If nums2 has remaining elements, copy them
    # (nums1's remaining elements are already in place)
    while p2 >= 0:
        nums1[p] = nums2[p2]
        p2 -= 1
        p -= 1
```

**Time Complexity:** O(m + n)  
- Single pass through both arrays

**Space Complexity:** O(1)  
- Only using a few pointers, no extra space

**Visual Example:**

```
nums1 = [1,2,3,0,0,0], m = 3
nums2 = [2,5,6], n = 3

Initial state:
nums1: [1, 2, 3, 0, 0, 0]
        p1→        p→
nums2: [2, 5, 6]
              p2→

Step 1: Compare 3 vs 6 → 6 is larger
nums1: [1, 2, 3, 0, 0, 6]
        p1→     p→
nums2: [2, 5, 6]
           p2→

Step 2: Compare 3 vs 5 → 5 is larger
nums1: [1, 2, 3, 0, 5, 6]
        p1→  p→
nums2: [2, 5, 6]
        p2→

Step 3: Compare 3 vs 2 → 3 is larger
nums1: [1, 2, 3, 3, 5, 6]
     p1→  p→
nums2: [2, 5, 6]
        p2→

Step 4: Compare 2 vs 2 → Equal, take from nums2
nums1: [1, 2, 2, 3, 5, 6]
     p1→p→
nums2: [2, 5, 6]
     p2→

Step 5: p2 < 0, done!
nums1: [1, 2, 2, 3, 5, 6]  ✓ Complete!
```

**Why This Works:**  
By filling from the end:
- We never overwrite unprocessed elements in `nums1`
- We don't need extra space for temporary storage
- Each element is placed exactly once
- The algorithm naturally handles all edge cases (empty arrays, all elements from one array, etc.)

**Pros:** Optimal time and space, elegant solution  
**Cons:** Slightly less intuitive than forward merge

---

### Approach 2: Merge and Sort (Brute Force)

**Intuition:**  
A straightforward but less efficient approach is to copy all elements from `nums2` into the remaining positions of `nums1`, then sort the entire array.

**Algorithm:**
1. Copy all elements from `nums2` to `nums1[m:]`
2. Sort `nums1` in-place

**Implementation:**

```python
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    # Copy nums2 into nums1
    nums1[m:m+n] = nums2
    
    # Sort the entire array
    nums1.sort()
```

**Time Complexity:** O((m + n) log(m + n))  
- Due to sorting

**Space Complexity:** O(1)  
- Sorting in-place (though Python's sort uses O(n) internally)

**When to Use:**  
This approach is simpler to code but less efficient. Use it only if:
- You need a quick solution and performance isn't critical
- The arrays are very small
- Code simplicity is more important than efficiency

**Note:** For interview purposes, you should aim for Approach 1 (the optimal solution).

**Pros:** Very simple, easy to understand  
**Cons:** Not optimal time complexity, doesn't utilize sorted property

---

### Approach 3: Use Extra Space (Forward Merge)

**Intuition:**  
Create a temporary array and merge both arrays forward into it, then copy back.

**Algorithm:**
1. Create temporary array of size `m + n`
2. Use two pointers to merge nums1 and nums2 into temp
3. Copy temp back to nums1

**Implementation:**

```python
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    temp = []
    p1, p2 = 0, 0
    
    while p1 < m and p2 < n:
        if nums1[p1] <= nums2[p2]:
            temp.append(nums1[p1])
            p1 += 1
        else:
            temp.append(nums2[p2])
            p2 += 1
    
    # Add remaining elements
    temp.extend(nums1[p1:m])
    temp.extend(nums2[p2:n])
    
    # Copy back
    nums1[:] = temp
```

**Time Complexity:** O(m + n)  
**Space Complexity:** O(m + n)  
- Uses extra array

**Pros:** Easier to understand than backwards merge  
**Cons:** Uses extra space, not optimal for this problem

---

## Common Mistakes to Avoid

1. **Starting from the beginning**
   - ❌ Wrong: Merging forward requires shifting elements
   - ✅ Correct: Merge backwards to use the empty space

2. **Forgetting to copy remaining nums2 elements**
   - ❌ Wrong: Only checking `p1 >= 0`
   - ✅ Correct: Copy any remaining nums2 elements after the main loop

3. **Not handling edge cases**
   - ❌ Wrong: Not checking for m=0 or n=0
   - ✅ Correct: Algorithm naturally handles these cases

4. **Modifying nums1 size**
   - ❌ Wrong: Trying to resize or return a new array
   - ✅ Correct: Modify nums1 in-place, it already has the right size

---

## Pattern Recognition

This problem teaches the **Three Pointers with Backwards Traversal** pattern for **merging sorted arrays in-place**:

### Key Concepts:
- **Backwards Traversal:** Start from the end to avoid overwriting
- **Three Pointers:** Two read pointers (p1, p2) and one write pointer (p)
- **In-Place Merge:** Use existing space, no extra array needed
- **Sorted Property:** Leverage that both arrays are already sorted

### Similar Problems:
- [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) - Similar concept with linked lists
- [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) - Merge from ends
- [986. Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) - Two pointer merge
- [148. Sort List](https://leetcode.com/problems/sort-list/) - Uses merge step

### Related Patterns:
- **Two Pointers:** Using multiple pointers for array problems
- **In-Place Algorithms:** Modifying data without extra space
- **Merge Step of Merge Sort:** Core sorting algorithm concept

---

## Testing Your Solution

```bash
# Run all tests
pytest python/coding_practice_best_practices/practice_problems/merge_sorted_array/test.py -v

# Run with verbose output
pytest python/coding_practice_best_practices/practice_problems/merge_sorted_array/test.py -vv
```

Or use the VS Code debugger with the "Run: Current Problem" configuration!

---

## Edge Cases to Consider

1. **Empty arrays:**
   - `m = 0` (all from nums2)
   - `n = 0` (all from nums1)
   - Both empty (though constraints say m+n >= 1)

2. **All elements from one array smaller:**
   - nums1 = [4,5,6], nums2 = [1,2,3]
   - nums1 = [1,2,3], nums2 = [4,5,6]

3. **Interleaved elements:**
   - nums1 = [1,3,5], nums2 = [2,4,6]

4. **Duplicate elements:**
   - nums1 = [1,2,2], nums2 = [2,2,3]

5. **Single element arrays:**
   - nums1 = [2,0], m=1, nums2 = [1], n=1

---

## Performance Optimization Tips

1. **Why backwards is better:**
   ```
   Forward:  Need to shift → O(n²) worst case
   Backward: Fill empty space → O(n) always
   ```

2. **Pointer management:**
   - Always check `p1 >= 0` and `p2 >= 0` before accessing
   - Remaining nums1 elements don't need to move
   - Only remaining nums2 elements need copying

3. **Implementation tricks:**
   ```python
   # Single line check for remaining nums2
   nums1[:p2+1] = nums2[:p2+1]
   
   # Or use slice assignment
   while p2 >= 0:
       nums1[p] = nums2[p2]
       p -= 1
       p2 -= 1
   ```

---

## Debugging Tips

1. **Print state after each iteration:**
   ```python
   print(f"p1={p1}, p2={p2}, p={p}, nums1={nums1}")
   ```

2. **Check boundary conditions:**
   - What happens when p1 or p2 reaches -1?
   - Are all elements from nums2 processed?

3. **Verify final state:**
   - Is nums1 sorted?
   - Are all m+n positions filled?
   - Did you modify nums1 in-place (not create new array)?

---

## Related Topics

- **Merge Sort:** This is essentially the merge step
- **Two Pointers:** Using multiple pointers effectively
- **In-Place Algorithms:** Space-efficient solutions
- **Sorted Array Problems:** Leveraging sorted properties

---

**Previous Problem:** Try [Remove Element](../remove_element/problem.md) first for a simpler two-pointer pattern!

