# Merge Two Sorted Lists - Solution Guide

**LeetCode Problem:** [#21 Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)

---

## Approaches

### Approach 1: Iterative with Dummy Node ⭐ Optimal
**(O(n + m) time, O(1) space)**

#### Intuition
The key insight is that we can build the merged list one node at a time by always choosing the smaller of the two current nodes. Using a dummy node simplifies the code by eliminating special cases for handling the head of the result list.

#### Algorithm
1. Create a dummy node to serve as the start of the merged list
2. Keep a pointer (`current`) to the last node in the merged list
3. While both lists have nodes remaining:
   - Compare the values of the current nodes in both lists
   - Link the smaller node to `current.next`
   - Move the pointer in the list from which we took the node
   - Move `current` forward
4. After one list is exhausted, link the remaining nodes from the other list
5. Return `dummy.next` (the actual head of the merged list)

#### Implementation

```python
def solution(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    # Create a dummy node to simplify edge cases
    dummy = ListNode(0)
    current = dummy
    
    # Merge while both lists have nodes
    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next
    
    # Attach remaining nodes (at most one list has remaining nodes)
    current.next = list1 if list1 else list2
    
    return dummy.next
```

#### Complexity Analysis
- **Time Complexity:** O(n + m) where n and m are the lengths of list1 and list2
  - We visit each node exactly once
- **Space Complexity:** O(1)
  - We only use a constant amount of extra space (dummy and current pointers)
  - We're not creating new nodes, just rearranging existing ones

#### Visual Example

```
Initial:
list1: 1 -> 2 -> 4
list2: 1 -> 3 -> 4
dummy: 0

Step 1: Compare 1 and 1 (equal, take from list1)
dummy: 0 -> 1
list1: 2 -> 4
list2: 1 -> 3 -> 4

Step 2: Compare 2 and 1 (list2 is smaller)
dummy: 0 -> 1 -> 1
list1: 2 -> 4
list2: 3 -> 4

Step 3: Compare 2 and 3 (list1 is smaller)
dummy: 0 -> 1 -> 1 -> 2
list1: 4
list2: 3 -> 4

Step 4: Compare 4 and 3 (list2 is smaller)
dummy: 0 -> 1 -> 1 -> 2 -> 3
list1: 4
list2: 4

Step 5: Compare 4 and 4 (equal, take from list1)
dummy: 0 -> 1 -> 1 -> 2 -> 3 -> 4
list1: None
list2: 4

Step 6: list1 is None, attach remaining list2
dummy: 0 -> 1 -> 1 -> 2 -> 3 -> 4 -> 4

Return dummy.next: 1 -> 1 -> 2 -> 3 -> 4 -> 4
```

#### Pros/Cons
✅ Pros:
- Easy to understand and implement
- Constant space complexity
- Good for interviews

❌ Cons:
- Requires careful pointer manipulation

---

### Approach 2: Recursive
**(O(n + m) time, O(n + m) space)**

#### Intuition
The merge operation can be defined recursively: 
- If one list is empty, return the other
- Otherwise, pick the smaller head, and recursively merge the rest

#### Algorithm
1. Base cases: if either list is None, return the other list
2. Compare the values of the current nodes
3. Make the smaller node the head of the merged list
4. Recursively merge the rest of the lists
5. Return the head of the merged list

#### Implementation

```python
def solution(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    # Base cases
    if not list1:
        return list2
    if not list2:
        return list1
    
    # Recursive case: pick smaller node and merge the rest
    if list1.val <= list2.val:
        list1.next = self.solution(list1.next, list2)
        return list1
    else:
        list2.next = self.solution(list1, list2.next)
        return list2
```

#### Complexity Analysis
- **Time Complexity:** O(n + m)
  - Each node is visited once in the recursion
- **Space Complexity:** O(n + m)
  - Recursion stack depth is proportional to the total number of nodes

#### Visual Example

```
merge([1,2,4], [1,3,4])
├─ list1.val (1) <= list2.val (1)
│  ├─ Take 1 from list1
│  └─ list1.next = merge([2,4], [1,3,4])
│     ├─ list2.val (1) < list1.val (2)
│     │  ├─ Take 1 from list2
│     │  └─ list2.next = merge([2,4], [3,4])
│     │     ├─ list1.val (2) < list2.val (3)
│     │     │  ├─ Take 2 from list1
│     │     │  └─ list1.next = merge([4], [3,4])
│     │     │     ├─ list2.val (3) < list1.val (4)
│     │     │     │  ├─ Take 3 from list2
│     │     │     │  └─ list2.next = merge([4], [4])
│     │     │     │     ├─ list1.val (4) <= list2.val (4)
│     │     │     │     │  ├─ Take 4 from list1
│     │     │     │     │  └─ list1.next = merge(None, [4])
│     │     │     │     │     └─ Return [4]
│     │     │     │     └─ Return [4,4]
│     │     │     └─ Return [3,4,4]
│     │     └─ Return [2,3,4,4]
│     └─ Return [1,2,3,4,4]
└─ Return [1,1,2,3,4,4]
```

#### Pros/Cons
✅ Pros:
- Very elegant and concise code
- Easy to understand conceptually
- Natural way to think about merging

❌ Cons:
- Uses O(n + m) space for recursion stack
- Risk of stack overflow for very long lists
- Not as efficient for large inputs

---

## Common Mistakes

❌ **Mistake 1:** Forgetting to handle empty lists
```python
# Wrong - will crash if list1 or list2 is None
while list1 and list2:
    # ...
# Forgot to attach remaining nodes!
return dummy.next
```

✅ **Correct:**
```python
# After the loop, attach the remaining nodes
current.next = list1 if list1 else list2
```

❌ **Mistake 2:** Creating new nodes instead of reusing existing ones
```python
# Wrong - creates new nodes (wastes space)
if list1.val <= list2.val:
    current.next = ListNode(list1.val)
```

✅ **Correct:**
```python
# Reuse existing nodes
if list1.val <= list2.val:
    current.next = list1
```

❌ **Mistake 3:** Not moving the current pointer forward
```python
# Wrong - current pointer never moves!
while list1 and list2:
    if list1.val <= list2.val:
        current.next = list1
        list1 = list1.next
    # Missing: current = current.next
```

✅ **Correct:**
```python
while list1 and list2:
    if list1.val <= list2.val:
        current.next = list1
        list1 = list1.next
    current = current.next  # Don't forget this!
```

---

## Pattern Recognition

This problem demonstrates the **Linked List Merge Pattern** with these key concepts:

1. **Dummy Node Technique**: Simplifies edge cases by providing a consistent starting point
2. **Two Pointers**: Track positions in both input lists simultaneously
3. **In-place Modification**: Reuse existing nodes rather than creating new ones
4. **Recursive Thinking**: Problem can be broken down into smaller subproblems

### When to use this pattern:
- Merging sorted sequences
- Building new linked lists from existing ones
- Problems requiring comparison of elements from multiple sources

---

## Similar Problems

- [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) (Hard) - Extension to k lists
- [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) (Easy) - Array version
- [Sort List](https://leetcode.com/problems/sort-list/) (Medium) - Uses merge sort
- [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) (Easy) - Two pointer technique

---

## Edge Cases to Consider

1. **Both lists empty:** Return None
2. **One list empty:** Return the other list
3. **Lists of different lengths:** Properly attach remaining nodes
4. **Duplicate values:** Handle correctly (both should appear in result)
5. **Single node lists:** Should work correctly
6. **All values same:** Should maintain all nodes

---

## Testing Your Solution

Run the test suite:

```bash
pytest python/coding_practice_best_practices/practice_problems/merge_two_sorted_lists/test.py -v
```

The test cases cover:
- Basic merge with interleaved values
- Empty lists (both and one)
- Different length lists
- No overlap scenarios
- Single element lists
- Duplicate values
- Negative numbers

---

## Related Topics

### Linked Lists
- [Linked List Basics](https://www.geeksforgeeks.org/data-structures/linked-list/)
- [Dummy Node Technique](https://leetcode.com/discuss/study-guide/1789149/dummy-node-technique-for-linked-list-problems)

### Recursion
- [Recursion in Linked Lists](https://www.geeksforgeeks.org/recursive-insertion-and-traversal-linked-list/)

### Merge Algorithms
- [Merge Sort](https://www.geeksforgeeks.org/merge-sort/) - Uses similar merging concept

