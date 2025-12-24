# LeetCode Practice - Cheat Sheet

## 🚀 Quick Commands

| Action | Command |
|--------|---------|
| **Start coding** | Open in container → Copy template → Code → F5 |
| **Run current file** | `F5` → "Run Current Python File" |
| **Debug current file** | `F5` → "Debug Current Python File" |
| **Run all tests** | `F5` → "Run All Tests (pytest)" |
| **Format code** | Save file (auto-formats) or `Shift+Alt+F` |
| **Toggle breakpoint** | `F9` or click left margin |

## 📝 Problem Template

```python
"""
LeetCode #XXX: Problem Name
Difficulty: Easy/Medium/Hard

Problem description here.
"""
from typing import List

class Solution:
    def solution(self, input_param):
        """
        Your solution here.
        
        Time: O(?)
        Space: O(?)
        """
        pass

if __name__ == "__main__":
    sol = Solution()
    
    # Test cases
    assert sol.solution(input1) == expected1
    print("✓ Test 1 passed")
    
    assert sol.solution(input2) == expected2
    print("✓ Test 2 passed")
    
    print("All tests passed! 🎉")
```

## 🎯 Common Patterns

### Multiple Test Cases

```python
test_cases = [
    (input1, expected1),
    (input2, expected2),
    (input3, expected3),
]

for i, (inp, exp) in enumerate(test_cases, 1):
    result = sol.solution(inp)
    assert result == exp, f"Test {i} failed!"
    print(f"✓ Test {i} passed")
```

### With Description

```python
test_cases = [
    ("empty array", [], 0),
    ("single element", [1], 1),
    ("multiple elements", [1,2,3], 6),
]

for desc, inp, exp in test_cases:
    result = sol.solution(inp)
    assert result == exp, f"{desc} failed!"
    print(f"✓ {desc} passed")
```

### Timing Your Solution

```python
import time

start = time.perf_counter()
result = sol.solution(large_input)
elapsed = time.perf_counter() - start

print(f"Result: {result}")
print(f"Time: {elapsed*1000:.2f}ms")
```

## 🔍 Debugging Tips

### Print Debugging

```python
def solution(self, nums):
    print(f"Input: {nums}")  # See what's coming in
    
    result = self.helper(nums)
    print(f"Result: {result}")  # See what's going out
    
    return result
```

### Breakpoint Debugging

1. Click left of line number (red dot appears)
2. Press `F5` → "Debug Current Python File"
3. Use:
   - `F10` - Step over (next line)
   - `F11` - Step into (enter function)
   - `Shift+F11` - Step out (exit function)
   - `F5` - Continue to next breakpoint

### Watch Variables

While debugging:
1. Go to "Run and Debug" sidebar
2. Look at "Variables" section
3. Or hover over any variable to see its value

## 📦 Common Imports

```python
# Data structures
from typing import List, Dict, Set, Tuple, Optional
from collections import defaultdict, Counter, deque
import heapq

# Math
import math

# Advanced
from functools import lru_cache  # For memoization
import itertools
import bisect
```

## 🛠️ Common Data Structure Templates

### Graph (Adjacency List)

```python
def build_graph(edges: List[List[int]]) -> Dict[int, List[int]]:
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # Remove for directed graph
    return graph
```

### DFS

```python
def dfs(node, visited):
    if node in visited:
        return
    visited.add(node)
    
    for neighbor in graph[node]:
        dfs(neighbor, visited)
```

### BFS

```python
from collections import deque

def bfs(start):
    queue = deque([start])
    visited = {start}
    
    while queue:
        node = queue.popleft()
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

### Binary Search

```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
```

### Sliding Window

```python
def sliding_window(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i-k]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### Two Pointers

```python
def two_pointers(arr):
    left, right = 0, len(arr) - 1
    
    while left < right:
        if condition:
            left += 1
        else:
            right -= 1
```

## 🎓 Complexity Quick Reference

| Operation | Time | Space |
|-----------|------|-------|
| Array access | O(1) | O(1) |
| Array search | O(n) | O(1) |
| Array insert/delete | O(n) | O(1) |
| Dict/Set access | O(1) avg | O(n) |
| Dict/Set insert/delete | O(1) avg | O(n) |
| List append | O(1) avg | O(n) |
| List pop() | O(1) | O(n) |
| List pop(0) | O(n) | O(n) |
| Sort | O(n log n) | O(n) |
| BFS/DFS | O(V+E) | O(V) |
| Binary Search | O(log n) | O(1) |
| Heap push/pop | O(log n) | O(n) |

## 📱 Useful Python Snippets

### List Comprehension

```python
# Create list
squares = [x**2 for x in range(10)]

# Filter
evens = [x for x in range(10) if x % 2 == 0]

# Transform and filter
doubled_evens = [x*2 for x in range(10) if x % 2 == 0]
```

### Counter

```python
from collections import Counter

# Count frequencies
count = Counter([1,1,2,2,2,3])
# Counter({2: 3, 1: 2, 3: 1})

# Most common
count.most_common(2)  # [(2, 3), (1, 2)]
```

### DefaultDict

```python
from collections import defaultdict

# Auto-initialize to list
graph = defaultdict(list)
graph[1].append(2)  # No KeyError!

# Auto-initialize to int (for counting)
count = defaultdict(int)
count['a'] += 1  # Works without initialization
```

### Sorting

```python
# Sort list in-place
arr.sort()

# Return sorted copy
sorted_arr = sorted(arr)

# Sort by key
points.sort(key=lambda p: p[0])  # Sort by first element

# Sort by multiple keys
people.sort(key=lambda p: (p.age, p.name))
```

### Min/Max Heap

```python
import heapq

# Min heap (default)
heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
smallest = heapq.heappop(heap)  # 1

# Max heap (negate values)
max_heap = []
heapq.heappush(max_heap, -3)
heapq.heappush(max_heap, -1)
largest = -heapq.heappop(max_heap)  # 3
```

## 🚨 Common Gotchas

### Mutable Default Arguments

```python
# ❌ BAD
def func(arr=[]):
    arr.append(1)
    return arr

# ✅ GOOD
def func(arr=None):
    if arr is None:
        arr = []
    arr.append(1)
    return arr
```

### List Multiplication

```python
# ❌ BAD (creates references to same list)
matrix = [[0] * 3] * 3
matrix[0][0] = 1  # Changes ALL rows!

# ✅ GOOD
matrix = [[0] * 3 for _ in range(3)]
```

### Integer Division

```python
# Python 3 behavior
5 / 2   # 2.5 (float division)
5 // 2  # 2 (floor division)
-5 // 2 # -3 (floors towards -infinity)

# For LeetCode, use:
int(5 / 2)   # 2 (truncates towards zero)
```

## 💾 Save This!

Bookmark this file and reference it while solving problems!

---

Happy coding! 🚀 Press F5 to start!

