# 9. Palindrome Number

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [9. Palindrome Number](https://leetcode.com/problems/palindrome-number/)

## Problem

Given an integer `x`, return `true` if it reads the same forwards and backwards, and `false` otherwise.

**Constraints:** `-2³¹ ≤ x ≤ 2³¹ − 1`.

## Approach

**A negative check, then compare the decimal string with its reverse.**

- Negative numbers can never be palindromes (`-121` reads `121-` backwards).
- For the rest, `str(x) == str(x)[::-1]` is a palindrome test that runs entirely in C.

## Code Walkthrough

```python
class Solution:
    def isPalindrome(self, x: int, _str=str) -> bool:
        return x >= 0 and (s := _str(x)) == s[::-1]
```

- **`_str=str` default argument:** binds the built-in `str` as a local parameter. Python then looks it up with the fast local-variable lookup instead of searching globals and builtins. LeetCode never passes this argument.
- **`x >= 0 and ...`:** short-circuits, so negative numbers return `False` without any string conversion.
- **`(s := _str(x))`:** the walrus operator converts the number once and reuses the string for both sides of the comparison.
- **`s[::-1]`:** reverses the string with a single C-level slice.

## Complexity

| Time | Space |
|------|-------|
| `O(d)` | `O(d)` |

`d ≤ 10` is the number of digits, so this is effectively `O(1)`.

## Edge Cases

- **Negative numbers:** always `False`.
- **Zero and single digits:** always `True`.
- **Trailing zero** (`10`): `"10"` vs `"01"`, so `False`.

> **Note:** LeetCode's follow-up asks for a solution without string conversion (e.g. reversing half of the number arithmetically). This solution uses strings because the C-level operations are faster in CPython.
