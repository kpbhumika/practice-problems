# Remove Duplicates from Sorted Array - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Two Pointers (In-Place) ⭐ Optimal

**Intuition:**  
Since the array is sorted, all duplicates will be adjacent to each other. We can use two pointers:
- `i`: slow pointer that tracks the position where the next unique element should be placed
- `j`: fast pointer that scans through the array

**Key Insight:**  
We only need to keep one copy of each unique element. When we find a new unique element (different from the previous one), we place it at the next available position.

**Algorithm:**
1. If the array is empty, return 0
2. Initialize `i = 0` (position for next unique element, starting from index 0 since first element is always unique)
3. Iterate through the array with pointer `j` starting from index 1:
   - If `nums[j] != nums[i]`, we found a new unique element:
     - Increment `i`
     - Copy `nums[j]` to `nums[i]`
   - If `nums[j] == nums[i]`, it's a duplicate, so skip it
4. Return `i + 1` (the count of unique elements)

**Visualization:**

```
Initial: nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
                 i
                 
Step 1: j=1, nums[j]=0 == nums[i]=0 (duplicate, skip)
        [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
         i     j

Step 2: j=2, nums[j]=1 != nums[i]=0 (unique!)
        i++, nums[i] = nums[j]
        [0, 1, 1, 1, 1, 2, 2, 3, 3, 4]
            i     j

Step 3: j=3, nums[j]=1 == nums[i]=1 (duplicate, skip)
        [0, 1, 1, 1, 1, 2, 2, 3, 3, 4]
            i        j

Step 4: j=4, nums[j]=1 == nums[i]=1 (duplicate, skip)
        [0, 1, 1, 1, 1, 2, 2, 3, 3, 4]
            i           j

Step 5: j=5, nums[j]=2 != nums[i]=1 (unique!)
        i++, nums[i] = nums[j]
        [0, 1, 2, 1, 1, 2, 2, 3, 3, 4]
               i           j

... continue until j reaches the end ...

Final:  [0, 1, 2, 3, 4, _, _, _, _, _]
                    i
        Return i + 1 = 5
```

**Step-by-Step Example:**

```
nums = [1, 1, 2]

Initial state:
  [1, 1, 2]
   i

Iteration 1: j=1
  - nums[1] = 1, nums[0] = 1 → Equal (duplicate)
  - Skip
  [1, 1, 2]
   i     j

Iteration 2: j=2
  - nums[2] = 2, nums[0] = 1 → Different (unique!)
  - i++ → i = 1
  - nums[1] = nums[2] = 2
  [1, 2, 2]
      i     j

End of array. Return i + 1 = 2 ✓
```

**Time Complexity:** O(n)  
- We traverse the array once with the fast pointer `j`
- Each element is visited exactly once

**Space Complexity:** O(1)  
- Only using two pointers `i` and `j`
- No extra space needed (in-place modification)

**Pros:** Optimal time and space complexity, simple and elegant  
**Cons:** Modifies the input array (required by the problem)

---

### Approach 2: Set Approach (Not Optimal)

**Note:** This approach doesn't meet the problem requirements since we need to modify the array in-place, but it's worth understanding why it doesn't work.

**Why it doesn't work:**

```python
unique = list(set(nums))
unique.sort()
# This creates a NEW list, not modifying in-place
```

The problem requires modifying the **existing** array, not creating a new one. Also, this would be O(n) space, which is not optimal.

---

## Common Mistakes to Avoid

1. **Not handling edge cases**
   - ❌ Wrong: Not checking if the array is empty
   - ✅ Correct: Handle arrays of size 0 or 1

2. **Starting pointers at wrong positions**
   - ❌ Wrong: Starting both `i` and `j` at 0
   - ✅ Correct: `i = 0`, `j = 1` (first element is always unique)

3. **Returning wrong value**
   - ❌ Wrong: Returning `i` (the index)
   - ✅ Correct: Returning `i + 1` (the count)

4. **Forgetting to copy the element**
   - ❌ Wrong: Only incrementing `i` without copying `nums[j]`
   - ✅ Correct: Both increment `i` AND copy `nums[j]` to `nums[i]`

5. **Creating new array instead of in-place**
   - ❌ Wrong: `result = []` and building a new list
   - ✅ Correct: Modify the existing `nums` array

---

## Pattern Recognition

This problem introduces the **Two Pointers (Slow-Fast) Pattern** for in-place array operations:

**Pattern:** When you need to modify an array in-place based on some condition:
1. Use a slow pointer to track where to write
2. Use a fast pointer to scan through the array
3. Copy elements from fast pointer to slow pointer when condition is met

**Key Characteristics:**
- In-place modification required
- Reading and writing happen at different positions
- Fast pointer moves ahead, slow pointer follows selectively

**Similar Problems:**
- Remove Element
- Move Zeroes
- Remove Duplicates from Sorted Array II (allow 2 duplicates)
- Partition Array

---

## Implementation Tips

### Python List Operations

```python
# Compare adjacent elements
if nums[j] != nums[i]:
    # Place unique element
    nums[i] = nums[j]

# Return count, not index
return i + 1  # Not just i
```

### Edge Cases to Consider
- Empty array: `[]` → return 0
- Single element: `[1]` → return 1
- No duplicates: `[1, 2, 3]` → return 3
- All duplicates: `[1, 1, 1, 1]` → return 1
- Two elements (same): `[1, 1]` → return 1
- Two elements (different): `[1, 2]` → return 2

---

## Why This Solution Works

**Key observations:**
1. **Sorted array property:** All duplicates are adjacent
2. **In-place requirement:** We can overwrite duplicates with unique elements
3. **Order preservation:** Slow pointer ensures relative order is maintained
4. **Space efficiency:** Only need two pointers, no extra arrays

**Invariant maintained:**
- `nums[0...i]` contains all unique elements seen so far
- `nums[i+1...j-1]` are duplicates we've processed
- `nums[j...n-1]` are elements we haven't processed yet

---

## Test Your Understanding

Before looking at the solution, try to answer:

1. **Why do we start the fast pointer at index 1, not 0?**
   <details>
   <summary>Answer</summary>
   The first element is always unique (there's nothing before it to compare with), so we can start comparing from the second element.
   </details>

2. **What happens if we return `i` instead of `i + 1`?**
   <details>
   <summary>Answer</summary>
   We'd be off by one. If `i` is at index 4, it means we have 5 unique elements (indices 0-4), so we need to return 5, not 4.
   </details>

3. **Can we solve this without the sorted property?**
   <details>
   <summary>Answer</summary>
   Not efficiently with the same approach. Without sorting, we'd need a hash set to track duplicates, which would be O(n) space. The sorted property allows us to use O(1) space.
   </details>

4. **What if duplicates could appear more than twice in a row?**
   <details>
   <summary>Answer</summary>
   The algorithm still works! The fast pointer will keep moving past all duplicates until it finds a different element.
   </details>

---

## Related Topics

- **Two Pointers:** Slow and fast pointer technique
- **In-Place Algorithms:** Modifying array without extra space
- **Array Manipulation:** Working with sorted arrays
- **Space-Time Tradeoff:** Achieving O(1) space by leveraging sorted property

---

## Next Steps

After solving this problem:
1. Draw out the pointer movements on paper with an example
2. Implement the solution and run the test cases
3. Try explaining the algorithm to someone else (rubber duck debugging!)
4. Solve related problems: "Remove Element", "Move Zeroes"
5. Challenge: Modify to allow each element to appear at most **twice**

---

**Good luck! Focus on understanding why the two pointers work, not just memorizing the code.** 🚀

