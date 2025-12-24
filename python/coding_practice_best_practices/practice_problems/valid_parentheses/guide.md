# Valid Parentheses - Solution Guide

This guide contains approaches, explanations, and teaching materials for solving this problem.

---

## Approaches

### Approach 1: Stack (Optimal) ⭐

**Time Complexity:** O(n)  
**Space Complexity:** O(n)

**Intuition:**  
This is a classic stack problem. The key insight is that when we encounter a closing bracket, it must match the **most recent** unmatched opening bracket. This "most recent" requirement naturally maps to a stack's Last-In-First-Out (LIFO) property.

**Key Insight:**  
- When we see an opening bracket `(`, `{`, or `[`, we need to remember it for later
- When we see a closing bracket `)`, `}`, or `]`, it should match the **most recently seen** opening bracket
- A stack is perfect for tracking the "most recently seen" item

**Algorithm:**

1. Create an empty stack
2. Create a mapping of closing brackets to opening brackets: `{')': '(', '}': '{', ']': '['}`
3. Iterate through each character in the string:
   - If it's an opening bracket `(`, `{`, or `[`: push it onto the stack
   - If it's a closing bracket `)`, `}`, or `]`:
     - Check if the stack is empty (no matching opening bracket) → return False
     - Pop from the stack and check if it matches the closing bracket → if not, return False
4. After processing all characters, the stack should be empty (all opened brackets were closed)
   - If stack is empty → return True
   - If stack is not empty → return False (unclosed opening brackets)

**Visual Example:**

```
Input: s = "([{}])"

Step-by-step:
1. char = '(' → stack: ['(']
2. char = '[' → stack: ['(', '[']
3. char = '{' → stack: ['(', '[', '{']
4. char = '}' → pop '{', matches! → stack: ['(', '[']
5. char = ']' → pop '[', matches! → stack: ['(']
6. char = ')' → pop '(', matches! → stack: []

Stack is empty ✓ → return True
```

**Another Example (Invalid):**

```
Input: s = "([)]"

Step-by-step:
1. char = '(' → stack: ['(']
2. char = '[' → stack: ['(', '[']
3. char = ')' → pop '[', but '[' ≠ '(' (doesn't match ')') ✗
   → return False
```

**Implementation:**

```python
class ValidParentheses:
    def solution(self, s: str) -> bool:
        # Stack to keep track of opening brackets
        stack = []
        
        # Mapping of closing brackets to their corresponding opening brackets
        closing_to_opening = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        
        for char in s:
            if char in closing_to_opening:
                # It's a closing bracket
                # Check if we have a matching opening bracket
                if not stack or stack[-1] != closing_to_opening[char]:
                    return False
                stack.pop()
            else:
                # It's an opening bracket
                stack.append(char)
        
        # Valid if all opening brackets were closed
        return len(stack) == 0
```

**Alternative Implementation (Check for opening brackets explicitly):**

```python
class ValidParentheses:
    def solution(self, s: str) -> bool:
        stack = []
        
        for char in s:
            # If opening bracket, push to stack
            if char in '({[':
                stack.append(char)
            else:
                # It's a closing bracket
                if not stack:
                    return False
                
                top = stack.pop()
                
                # Check if the brackets match
                if char == ')' and top != '(':
                    return False
                if char == '}' and top != '{':
                    return False
                if char == ']' and top != '[':
                    return False
        
        # All opening brackets should be closed
        return len(stack) == 0
```

**Complexity Analysis:**

- **Time Complexity:** O(n) where n is the length of the string
  - We iterate through the string once
  - Each push/pop operation on the stack is O(1)
  
- **Space Complexity:** O(n) in the worst case
  - If all characters are opening brackets, the stack will contain all of them
  - Example: `s = "((((("` → stack will have n elements

**Pros:**
- Optimal time complexity
- Intuitive and clean solution
- Easy to extend for additional bracket types

**Cons:**
- Requires extra space for the stack

---

## Common Mistakes to Avoid

1. **Forgetting to check if stack is empty before popping**
   ```python
   # ❌ Wrong - will cause error if stack is empty
   top = stack.pop()
   
   # ✅ Correct - check first
   if not stack:
       return False
   top = stack.pop()
   ```

2. **Not checking if stack is empty at the end**
   ```python
   # ❌ Wrong - doesn't catch unclosed opening brackets
   return True
   
   # ✅ Correct - ensure all brackets were closed
   return len(stack) == 0
   ```

3. **Comparing the closing bracket to the stack instead of opening bracket**
   ```python
   # ❌ Wrong
   if stack[-1] != ')':  # Comparing to closing bracket
   
   # ✅ Correct  
   if stack[-1] != '(':  # Comparing to opening bracket
   ```

4. **Not handling empty string**
   - Empty string should return True (no brackets to match)
   - The algorithm naturally handles this: stack starts empty, remains empty

---

## Pattern Recognition

This problem demonstrates the **Stack Matching Pattern**, which is useful for:

**When to use a stack:**
- You need to match pairs (brackets, tags, etc.)
- You care about the "most recent" unmatched item
- Order matters (Last In, First Out)
- Nested structures

**Similar Problems:**
- Minimum Add to Make Parentheses Valid
- Longest Valid Parentheses
- Remove Invalid Parentheses
- Score of Parentheses
- Valid Parenthesis String
- Minimum Remove to Make Valid Parentheses

**Key Pattern Elements:**
1. **Push:** When you see an opening element
2. **Pop and Compare:** When you see a closing element
3. **Final Check:** Ensure stack is empty (all opened items were closed)

---

## Edge Cases to Consider

1. **Empty string:** `""` → True (no brackets to validate)
2. **Only opening brackets:** `"((("` → False (unclosed brackets)
3. **Only closing brackets:** `")))"` → False (no matching opening)
4. **Single pair:** `"()"` → True
5. **Wrong type match:** `"(]"` → False
6. **Wrong order:** `"([)]"` → False (crossed matching)
7. **Correct nesting:** `"([{}])"` → True
8. **Multiple pairs:** `"()[]{}"` → True

---

## Testing Your Understanding

Before moving on, make sure you can answer these:

1. **Why can't we use a simple counter to track opening and closing brackets?**
   <details>
   <summary>Answer</summary>
   Because we need to ensure brackets are closed in the **correct order** and with the **correct type**. A counter can tell us if counts match, but not if the order or types are correct. For example, "([)]" has equal counts but wrong order.
   </details>

2. **What happens if we encounter a closing bracket and the stack is empty?**
   <details>
   <summary>Answer</summary>
   This means we have a closing bracket with no corresponding opening bracket, so the string is invalid. We should return False immediately.
   </details>

3. **Why do we check if the stack is empty at the end?**
   <details>
   <summary>Answer</summary>
   If the stack is not empty at the end, it means there are unmatched opening brackets. All opening brackets must be closed for the string to be valid.
   </details>

4. **What's the space complexity in the best case?**
   <details>
   <summary>Answer</summary>
   O(n/2) which is still O(n). Example: "()()()" - at most we'll have 1 opening bracket in the stack at a time, but we still need to process all n characters. The worst case is O(n) when all are opening brackets: "(((((".
   </details>

---

## Alternative Approaches

### Approach 2: Replace Pairs (Not Recommended)

**Intuition:**  
Repeatedly find and remove valid pairs until no more can be removed, then check if string is empty.

**Algorithm:**
```python
def solution(s: str) -> bool:
    while '()' in s or '[]' in s or '{}' in s:
        s = s.replace('()', '').replace('[]', '').replace('{}', '')
    return s == ''
```

**Time Complexity:** O(n²)  
- Each replacement pass is O(n)
- May need up to n/2 passes

**Space Complexity:** O(n) for string operations

**Why not optimal:**
- Much slower than stack approach
- Creates new string objects repeatedly
- Not scalable

---

## Related Topics

- **Stacks:** LIFO data structure, push/pop operations
- **String Processing:** Character-by-character iteration
- **Matching Problems:** Pairing elements, validating structure
- **Bracket Notation:** Understanding nested structures

---

## Implementation Tips

### Python Stack Operations

```python
# Initialize empty stack
stack = []

# Push (add to end)
stack.append(item)

# Check if empty
if not stack:
    # handle empty case

# Peek (look at top without removing)
top = stack[-1]  # Don't pop yet

# Pop (remove and return top)
top = stack.pop()

# Check size
if len(stack) == 0:
    # stack is empty
```

### Using Dictionary for Cleaner Code

```python
# Map closing to opening for easy lookup
pairs = {')': '(', '}': '{', ']': '['}

if char in pairs:
    # It's a closing bracket
    if not stack or stack[-1] != pairs[char]:
        return False
    stack.pop()
```

---

## Testing Instructions

Run the tests with:

```bash
pytest python/coding_practice_best_practices/practice_problems/valid_parentheses/test.py -v
```

Or run all tests in the practice_problems directory:

```bash
pytest python/coding_practice_best_practices/practice_problems/ -v
```

---

## Next Steps

After solving this problem:

1. ✅ Implement the solution in `solution.py`
2. ✅ Run all test cases and ensure they pass
3. ✅ Try to solve it without looking at the guide first
4. ✅ Understand why stack is the natural data structure for this problem
5. ✅ Practice similar problems involving matching pairs

**Key Takeaway:** Whenever you see a matching/pairing problem where order matters and you need to track the "most recent" element, think STACK! 📚

---

**Good luck! Remember: Understanding the pattern is more important than memorizing the solution.** 🚀

