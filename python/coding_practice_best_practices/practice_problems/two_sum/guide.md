# Two Sum - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Brute Force

**Intuition:**  
Check every pair of numbers to see if they sum to the target.

**Algorithm:**
1. Use two nested loops
2. For each element at index `i`, check all elements after it
3. If `nums[i] + nums[j] == target`, return `[i, j]`

**Pseudocode:**

```python
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            return [i, j]
```

**Time Complexity:** O(n²)  
**Space Complexity:** O(1)

**Pros:** Simple to understand and implement  
**Cons:** Too slow for large inputs

---

### Approach 2: Hash Map (One Pass) ⭐ Optimal

**Intuition:**  
Instead of looking for the complement in the remaining array, we can store the numbers we've seen in a hash map. For each number, we check if its complement already exists in the map.

**Key Insight:**  
If we're looking at `nums[i]`, we need to find if `(target - nums[i])` exists in the array. A hash map allows us to check this in O(1) time.

**Algorithm:**
1. Create an empty hash map to store `{value: index}`
2. Iterate through the array with index `i` and value `num`
3. Calculate `complement = target - num`
4. If `complement` exists in the hash map, return `[map[complement], i]`
5. Otherwise, add `num` to the hash map with its index: `map[num] = i`

**Visualization:**

```mermaid
graph TD
    A[Start with nums = 2,7,11,15, target = 9] --> B[i=0, num=2]
    B --> C{Is 9-2=7 in map?}
    C -->|No| D[Add 2:0 to map]
    D --> E[i=1, num=7]
    E --> F{Is 9-7=2 in map?}
    F -->|Yes! Index 0| G[Return 0, 1]
```

**Step-by-Step Example:**

```
nums = [2, 7, 11, 15], target = 9

Step 1: i=0, num=2
  - complement = 9 - 2 = 7
  - Is 7 in map? No
  - Add to map: {2: 0}

Step 2: i=1, num=7
  - complement = 9 - 7 = 2
  - Is 2 in map? Yes! (index 0)
  - Return [0, 1] ✓
```

**Time Complexity:** O(n)  
- We traverse the list containing n elements only once
- Each lookup and insertion in the hash map takes O(1) time

**Space Complexity:** O(n)  
- The extra space required depends on the number of items stored in the hash map, which stores at most n elements

**Pros:** Optimal time complexity, single pass  
**Cons:** Uses extra space for the hash map

---

## Common Mistakes to Avoid

1. **Using the same element twice**
   - ❌ Wrong: Checking if `2 * nums[i] == target` and returning `[i, i]`
   - ✅ Correct: Always use different indices

2. **Forgetting to check before adding to map**
   - Make sure you check for the complement BEFORE adding the current number to the map
   - This prevents using the same element twice

3. **Not handling the order**
   - The problem asks for indices, not values
   - Make sure to return `[index1, index2]`, not `[value1, value2]`

---

## Pattern Recognition

This problem introduces the **Hash Map Complement Pattern**, which is extremely common in coding interviews:

**Pattern:** When you need to find two elements that satisfy a condition (sum, difference, etc.), consider:
1. Using a hash map to store elements you've seen
2. For each element, check if its "complement" exists in the map
3. The complement is what you need to complete the condition

**Similar Problems:**
- Two Sum II (sorted array - use two pointers instead)
- Three Sum
- Four Sum
- Two Sum IV - Input is a BST

---

## Implementation Tips

### Python Dictionary

```python
# Check if key exists
if key in hash_map:
    # ...

# Get value with default
value = hash_map.get(key, default_value)

# Add/Update
hash_map[key] = value
```

### Edge Cases to Consider
- Array with only 2 elements (minimum size)
- Negative numbers
- Target is 0
- Duplicate numbers in array

---

## Test Your Understanding

Before looking at the solution, try to answer:

1. **Why do we check for the complement BEFORE adding to the hash map?**
   <details>
   <summary>Answer</summary>
   To avoid using the same element twice. If we add first, we might find the current element itself as its complement (when target = 2 * element).
   </details>

2. **What's the space-time tradeoff between the two approaches?**
   <details>
   <summary>Answer</summary>
   Brute force: O(n²) time, O(1) space. Hash map: O(n) time, O(n) space. We trade space for time.
   </details>

3. **Can this problem be solved without extra space?**
   <details>
   <summary>Answer</summary>
   Not efficiently. Without extra space, we'd need nested loops (O(n²)). The hash map approach is optimal.
   </details>

---

## Related Topics

- **Hash Tables:** Fast lookups, insertions
- **Array Traversal:** Single pass vs. multiple passes
- **Space-Time Tradeoff:** Using extra space to improve time complexity
- **Complement Pattern:** Finding pairs that sum to a target

---

## Next Steps

After solving this problem:
1. Try to implement both the brute force and optimal solutions
2. Run the test cases to verify correctness
3. Analyze the time and space complexity of your solution
4. Try solving similar problems like "Two Sum II" with different constraints

---

**Good luck! Remember: Understanding the pattern is more important than memorizing the solution.** 🚀

