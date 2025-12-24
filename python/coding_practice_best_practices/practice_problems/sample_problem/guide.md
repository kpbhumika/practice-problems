# Fibonacci Number - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Naive Recursion (Currently Implemented)

**Intuition:**  
Directly implement the mathematical definition using recursion.

**Algorithm:**
1. Base case: If `n < 2`, return `n`
2. Recursive case: Return `fib(n-1) + fib(n-2)`

**Implementation:**

```python
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

**Time Complexity:** O(2^n)  
- Each call branches into two more calls, creating an exponential tree

**Space Complexity:** O(n)  
- Maximum depth of recursion stack

**Pros:** Simple and matches mathematical definition  
**Cons:** Extremely inefficient for larger values due to redundant calculations

---

### Approach 2: Recursion with Memoization ⭐ Efficient

**Intuition:**  
Store previously calculated Fibonacci numbers to avoid recalculating them.

**Algorithm:**
1. Create a dictionary/cache to store results
2. Before calculating, check if result exists in cache
3. If not, calculate recursively and store in cache
4. Return the cached result

**Implementation:**

```python
def fib(n: int) -> int:
    memo = {}
    
    def helper(n: int) -> int:
        if n < 2:
            return n
        if n in memo:
            return memo[n]
        
        memo[n] = helper(n - 1) + helper(n - 2)
        return memo[n]
    
    return helper(n)
```

**Time Complexity:** O(n)  
- Each Fibonacci number is calculated only once

**Space Complexity:** O(n)  
- Cache stores n values + recursion stack depth

**Pros:** Much faster than naive recursion  
**Cons:** Still uses extra space for cache and recursion stack

---

### Approach 3: Iterative (Bottom-Up DP) ⭐ Optimal

**Intuition:**  
Build up the solution from the bottom (F(0) and F(1)) to the top (F(n)).

**Algorithm:**
1. Handle base cases: n = 0 or n = 1
2. Initialize `prev = 0`, `curr = 1`
3. Iterate from 2 to n:
   - Calculate `next = prev + curr`
   - Update: `prev = curr`, `curr = next`
4. Return `curr`

**Implementation:**

```python
def fib(n: int) -> int:
    if n < 2:
        return n
    
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    
    return curr
```

**Time Complexity:** O(n)  
- Single loop from 2 to n

**Space Complexity:** O(1)  
- Only using two variables regardless of n

**Pros:** Optimal time and space, no recursion overhead  
**Cons:** Slightly less intuitive than recursive approach

---

### Approach 4: Matrix Exponentiation (Advanced)

**Intuition:**  
Use matrix multiplication and exponentiation to calculate in O(log n) time.

**Matrix Formula:**

```
[F(n+1)]   [1 1]^n   [1]
[F(n)  ] = [1 0]   * [0]
```

**Time Complexity:** O(log n)  
**Space Complexity:** O(1)

This approach is overkill for this problem but demonstrates advanced techniques!

---

## Common Mistakes to Avoid

1. **Forgetting base cases**
   - ❌ Wrong: Not handling n = 0 or n = 1
   - ✅ Correct: Always handle base cases first

2. **Stack overflow with naive recursion**
   - ❌ Wrong: Using naive recursion for large n
   - ✅ Correct: Use memoization or iterative approach

3. **Off-by-one errors**
   - ❌ Wrong: Loop from 1 to n instead of 2 to n
   - ✅ Correct: Start from 2 since F(0) and F(1) are base cases

4. **Not returning the value**
   - ❌ Wrong: Calculating but not returning
   - ✅ Correct: Always return the final result

---

## Pattern Recognition

This problem demonstrates several fundamental patterns:

### 1. **Recursion Pattern**
- Breaking down a problem into smaller subproblems
- Having clear base cases
- Combining results from subproblems

### 2. **Dynamic Programming Pattern**
- **Overlapping Subproblems:** F(n) uses F(n-1) and F(n-2)
- **Optimal Substructure:** Solution built from optimal solutions of subproblems
- **Memoization (Top-Down):** Store results as you recurse
- **Tabulation (Bottom-Up):** Build solution iteratively

### 3. **Space Optimization Pattern**
- When DP only needs the last few states, use variables instead of arrays

**Similar Problems:**
- Climbing Stairs (identical pattern!)
- House Robber (similar DP pattern)
- N-th Tribonacci Number (three previous values)
- Min Cost Climbing Stairs (DP with cost calculation)

---

## Visualization

### Recursion Tree (Naive Approach for n=5)

```
                    fib(5)
                   /      \
              fib(4)        fib(3)
             /     \        /     \
        fib(3)   fib(2)  fib(2)  fib(1)
        /   \     /   \   /   \
    fib(2) fib(1) ...  ...  ...
    /   \
fib(1) fib(0)
```

Notice how `fib(3)`, `fib(2)`, etc. are calculated multiple times! This is why memoization helps.

### Iterative Approach (n=5)

```
Step 0: prev=0, curr=1
Step 1: prev=1, curr=1  (0+1)
Step 2: prev=1, curr=2  (1+1)
Step 3: prev=2, curr=3  (1+2)
Step 4: prev=3, curr=5  (2+3)
Result: 5
```

---

## Running the Tests

```bash
# Run all tests
pytest practice_problems/sample_problem/test.py -v

# Run specific test
pytest practice_problems/sample_problem/test.py::TestSampleFibonacciProblem::test_fib_10 -v
```

---

## Implementation Tips

### Python-Specific

```python
# Tuple unpacking for swapping
prev, curr = curr, prev + curr

# Using lru_cache decorator for automatic memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

### Edge Cases to Consider
- `n = 0` → return 0
- `n = 1` → return 1
- `n = 2` → return 1 (not 2!)
- Large values (test performance of different approaches)

---

## Test Your Understanding

Before looking at optimized solutions, try to answer:

1. **Why is the naive recursive solution so slow?**
   <details>
   <summary>Answer</summary>
   Because it recalculates the same values exponentially many times. For example, fib(3) is calculated twice when computing fib(5).
   </details>

2. **What's the key insight that makes memoization work?**
   <details>
   <summary>Answer</summary>
   The problem has overlapping subproblems. By storing (caching) results, we ensure each subproblem is solved only once.
   </details>

3. **Can we do better than O(n) time?**
   <details>
   <summary>Answer</summary>
   Yes! Matrix exponentiation achieves O(log n), but it's more complex and usually not necessary for this problem.
   </details>

4. **How would you modify this for Tribonacci (sum of 3 previous numbers)?**
   <details>
   <summary>Answer</summary>
   Keep three variables (prev, curr, next) instead of two, and update all three in each iteration.
   </details>

---

## Related Topics

- **Recursion:** Function calling itself with smaller inputs
- **Dynamic Programming:** Optimizing recursive solutions
- **Memoization:** Top-down DP with caching
- **Space Optimization:** Reducing space complexity in DP
- **Mathematical Sequences:** Understanding recursive number patterns

---

## Next Steps

After understanding this sample problem:

1. ✅ **Try optimizing the solution:**
   - Implement the memoization approach
   - Implement the iterative approach
   - Compare performance

2. ✅ **Run and modify tests:**
   - Try larger values
   - Time different approaches
   - Add your own test cases

3. ✅ **Move to real problems:**
   - Solve [Problem #1: Two Sum](../two_sum/problem.md)
   - Continue with the [study plan](../../../../../docs/study_plan/STUDY_PLAN.md)

---

**Good luck! This is just the beginning of your LeetCode journey.** 🚀

