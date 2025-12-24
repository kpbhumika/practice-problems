# Binary Search - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Linear Search (Baseline - Not Optimal)

**Intuition:**  
Simply iterate through the array from start to end until we find the target or reach the end.

**Algorithm:**
1. Loop through each element in the array
2. If current element equals target, return its index
3. If we finish the loop without finding target, return -1

**Implementation:**

```python
def linear_search(nums: List[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1
```

**Time Complexity:** O(n)  
**Space Complexity:** O(1)

**Pros:** Simple to understand and implement  
**Cons:** ❌ Doesn't meet the O(log n) requirement. Doesn't take advantage of the sorted array!

---

### Approach 2: Binary Search (Iterative) ⭐ Optimal

**Intuition:**  
Since the array is sorted, we can eliminate half of the search space with each comparison. Start with the middle element - if our target is larger, we know it must be in the right half; if smaller, it must be in the left half.

**Key Insight:**  
This divide-and-conquer strategy gives us logarithmic time complexity. Each comparison cuts the problem size in half: n → n/2 → n/4 → n/8 ... → 1

**Algorithm:**
1. Initialize two pointers: `left = 0` and `right = len(nums) - 1`
2. While `left <= right`:
   - Calculate `mid = left + (right - left) // 2`
   - If `nums[mid] == target`, return `mid`
   - If `nums[mid] < target`, search right half: `left = mid + 1`
   - If `nums[mid] > target`, search left half: `right = mid - 1`
3. If we exit the loop, target doesn't exist, return -1

**Implementation:**

```python
def solution(self, nums: List[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    
    while left <= right:
        # Calculate mid (avoiding potential integer overflow)
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            # Target is in the right half
            left = mid + 1
        else:
            # Target is in the left half
            right = mid - 1
    
    # Target not found
    return -1
```

**Visualization:**

```
nums = [-1, 0, 3, 5, 9, 12], target = 9

Step 1: left=0, right=5, mid=2
  [-1, 0, 3, 5, 9, 12]
         ^
  nums[2] = 3 < 9, search right half

Step 2: left=3, right=5, mid=4
  [-1, 0, 3, 5, 9, 12]
               ^
  nums[4] = 9 == 9, found! Return 4 ✓
```

**Step-by-Step Example with Target Not Found:**

```
nums = [-1, 0, 3, 5, 9, 12], target = 2

Step 1: left=0, right=5, mid=2
  nums[2] = 3 > 2, search left half

Step 2: left=0, right=1, mid=0
  nums[0] = -1 < 2, search right half

Step 3: left=1, right=1, mid=1
  nums[1] = 0 < 2, search right half

Step 4: left=2, right=1
  left > right, exit loop. Return -1 ✓
```

**Time Complexity:** O(log n)  
- With each iteration, we cut the search space in half
- Maximum iterations = log₂(n)

**Space Complexity:** O(1)  
- Only using a constant amount of extra space for pointers

**Pros:** Optimal time complexity, meets problem requirements  
**Cons:** Requires array to be sorted

---

### Approach 3: Binary Search (Recursive)

**Intuition:**  
Same as iterative approach, but using recursion to express the divide-and-conquer nature more explicitly.

**Algorithm:**
Recursively search in either left or right half based on comparison with middle element.

**Implementation:**

```python
def solution(self, nums: List[int], target: int) -> int:
    def binary_search_recursive(left: int, right: int) -> int:
        if left > right:
            return -1
        
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            return binary_search_recursive(mid + 1, right)
        else:
            return binary_search_recursive(left, mid - 1)
    
    return binary_search_recursive(0, len(nums) - 1)
```

**Time Complexity:** O(log n)  
**Space Complexity:** O(log n) - due to recursion call stack

**Pros:** Clean and elegant, matches the divide-and-conquer concept  
**Cons:** Uses extra space for recursion stack, risk of stack overflow with very large arrays

---

## Common Mistakes to Avoid

1. **Integer Overflow in Mid Calculation**
   - ❌ Wrong: `mid = (left + right) // 2`
   - ✅ Correct: `mid = left + (right - left) // 2`
   - Why? In languages with fixed-size integers, `left + right` could overflow. Python handles big integers automatically, but it's good practice.

2. **Incorrect Loop Condition**
   - ❌ Wrong: `while left < right:` (might miss the case when left == right)
   - ✅ Correct: `while left <= right:`

3. **Off-by-One Errors**
   - When target > mid: should be `left = mid + 1` (not `mid`)
   - When target < mid: should be `right = mid - 1` (not `mid`)
   - Using `mid` itself would create an infinite loop!

4. **Not Returning -1**
   - Make sure to return -1 when target is not found

---

## Pattern Recognition

This problem teaches the **Binary Search Pattern**, one of the most important algorithms in computer science:

**When to Use Binary Search:**
- Array (or data structure) is **sorted**
- Need to achieve **O(log n)** time complexity
- Looking for a specific value or boundary condition

**Template to Remember:**

```python
left, right = 0, len(array) - 1

while left <= right:
    mid = left + (right - left) // 2
    
    if condition_met(mid):
        return mid  # or record answer
    elif should_search_right(mid):
        left = mid + 1
    else:
        right = mid - 1

return -1  # or default value
```

**Similar Problems:**
- LeetCode #35: Search Insert Position
- LeetCode #278: First Bad Version
- LeetCode #33: Search in Rotated Sorted Array
- LeetCode #34: Find First and Last Position of Element in Sorted Array
- LeetCode #69: Sqrt(x)

---

## Why Binary Search is O(log n)

Understanding the time complexity:

```
n = 8 elements
Step 1: Check 8 elements   → eliminate 4 elements
Step 2: Check 4 elements   → eliminate 2 elements
Step 3: Check 2 elements   → eliminate 1 element
Step 4: Check 1 element    → found or not found

Maximum steps = log₂(8) = 3 steps
```

For n = 1,000,000 elements:
- Linear search: up to 1,000,000 comparisons
- Binary search: up to log₂(1,000,000) ≈ 20 comparisons

That's the power of binary search! 🚀

---

## Edge Cases to Consider

1. **Single element array**
   - `nums = [5]`, `target = 5` → should return 0
   - `nums = [5]`, `target = 3` → should return -1

2. **Target is first element**
   - Ensure left boundary is checked correctly

3. **Target is last element**
   - Ensure right boundary is checked correctly

4. **Target doesn't exist**
   - Should return -1

5. **All negative numbers**
   - `nums = [-10, -5, -2]`, `target = -5` → should work correctly

---

## Python Implementation Tips

### Using Python's bisect module

Python provides a built-in `bisect` module for binary search:

```python
import bisect

def solution(self, nums: List[int], target: int) -> int:
    index = bisect.bisect_left(nums, target)
    if index < len(nums) and nums[index] == target:
        return index
    return -1
```

**Note:** While this works, in interviews you should implement binary search yourself to demonstrate understanding of the algorithm.

---

## Test Your Understanding

Before moving on, make sure you can answer:

1. **Why do we use `left + (right - left) // 2` instead of `(left + right) // 2`?**
   <details>
   <summary>Answer</summary>
   To avoid potential integer overflow in languages with fixed-size integers. While Python handles large integers automatically, this is a best practice from languages like Java/C++.
   </details>

2. **What's the difference between `while left <= right` vs `while left < right`?**
   <details>
   <summary>Answer</summary>
   `left <= right` allows checking when left and right point to the same element (crucial for correctness). Using `left < right` might miss the case where the target is the last remaining element.
   </details>

3. **Why is binary search O(log n) instead of O(n)?**
   <details>
   <summary>Answer</summary>
   Because we eliminate half the search space with each comparison. The number of times you can divide n by 2 until reaching 1 is log₂(n).
   </details>

4. **Can you use binary search on an unsorted array?**
   <details>
   <summary>Answer</summary>
   No! Binary search requires the array to be sorted. If you need to search an unsorted array, you'd have to either sort it first (O(n log n)) or use linear search (O(n)).
   </details>

---

## Testing Your Solution

Run the tests to verify your implementation:

```bash
# Run all tests
pytest practice_problems/binary_search/test.py -v

# Run a specific test
pytest practice_problems/binary_search/test.py::TestBinarySearch::test_case_1 -v
```

---

## Related Topics

- **Binary Search Template:** Master this for many variations
- **Divide and Conquer:** Breaking problems into smaller subproblems
- **Time Complexity Analysis:** Understanding logarithmic growth
- **Two Pointers:** Related technique for array problems

---

## Next Steps

After mastering this problem:
1. ✅ Implement both iterative and recursive versions
2. ✅ Run all test cases successfully
3. ✅ Explain why it's O(log n) to someone else
4. 🔄 Try "Search Insert Position" (LeetCode #35) - very similar pattern
5. 🔄 Try "First Bad Version" (LeetCode #278) - binary search variant

---

**Remember: Binary search is a fundamental algorithm. Practice it until you can implement it in your sleep!** 🌙



