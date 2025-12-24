# Valid Parentheses

**Difficulty:** Easy  
**LeetCode Problem:** [#20 Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)

<details>
<summary>🏷️ Tags (click to reveal)</summary>

`String`, `Stack`

</details>

---

## Problem Description

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

---

## Examples

### Example 1:

```
Input: s = "()"
Output: true
```

### Example 2:

```
Input: s = "()[]{}"
Output: true
```

### Example 3:

```
Input: s = "(]"
Output: false
Explanation: The opening '(' is closed by ']', which is the wrong type.
```

### Example 4:

```
Input: s = "([)]"
Output: false
Explanation: The brackets are not closed in the correct order.
```

### Example 5:

```
Input: s = "([{}])"
Output: true
Explanation: All brackets are properly nested and closed in order.
```

---

## Constraints

- `1 <= s.length <= 10^4`
- `s` consists of parentheses only `'()[]{}'`

---

## Hints

<details>
<summary>💡 Hint 1</summary>

When you encounter a closing bracket, what was the most recent opening bracket you saw? Does order matter?

</details>

<details>
<summary>💡 Hint 2</summary>

Think about matching pairs. What data structure naturally operates on a "most recent" or "last in, first out" basis?

</details>

<details>
<summary>💡 Hint 3</summary>

As you iterate through the string, you need to keep track of opening brackets and match them with their corresponding closing brackets. What happens when you see an opening bracket? What about a closing bracket?

</details>

<details>
<summary>💡 Hint 4</summary>

Consider what conditions would make the string invalid:
- A closing bracket with no matching opening bracket
- Opening brackets left unmatched at the end
- A closing bracket that doesn't match the type of the most recent opening bracket

</details>

---

## Next Steps

1. Try to solve the problem on your own using the hints above
2. Implement your solution in `solution.py`
3. Run the tests: `pytest python/coding_practice_best_practices/practice_problems/valid_parentheses/test.py -v`
4. If you get stuck or want to see different approaches, check out `guide.md`

---

**Good luck! 🚀**

