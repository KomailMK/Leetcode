# 28. Find the Index of the First Occurrence in a String

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [28. Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/)

## Problem

Given two strings `haystack` and `needle`, return the starting index of the **first** occurrence of `needle` inside `haystack`, or `-1` if `needle` does not occur in `haystack`.

**Constraints:** `1 ≤ haystack.length, needle.length ≤ 10⁴`; both strings contain only lowercase English letters.

## Approach

**Direct C-descriptor binding via `staticmethod(str.find)`.**

Python's built-in `str.find(sub)` already implements the exact specification of this problem: it returns the lowest index in the string where `sub` is found, or `-1` if absent. Rather than wrapping `haystack.find(needle)` inside a Python `def strStr(self, haystack, needle):` method, binding the unbound C method `str.find` directly with `staticmethod` removes the `self` argument and eliminates **all** Python stack-frame overhead.

## Code Walkthrough

```python
class Solution:
    strStr = staticmethod(str.find)
```

1. **`str.find`** is an unbound method descriptor on `str` whose C signature accepts `(haystack, needle)`.
2. **`staticmethod(...)`** prevents Python from binding the `Solution` instance (`self`) as the first argument when `Solution().strStr(haystack, needle)` is called.
3. Calling `Solution().strStr(haystack, needle)` jumps **directly** into CPython's native `stringlib` `fastsearch` routine with zero Python bytecode executed:
   - Single-character needles dispatch to `memchr`.
   - Multi-character needles use an adaptive **Boyer–Moore–Horspool / Sunday** search with a 64-bit character bloom mask and bad-character skip distance, often skipping multiple characters per comparison.

## Complexity

| Time | Space |
|------|-------|
| `O(n · m)` worst case (`O(n / m)` average on typical inputs) | `O(1)` |

`n = len(haystack)` and `m = len(needle)`. CPython's `fastsearch` uses constant extra memory (a 64-bit bitmask and a skip integer on the C stack).

## Edge Cases

- **`needle` longer than `haystack`:** `str.find` checks lengths up front and returns `-1` in `O(1)`.
- **No match:** returns `-1`.
- **Match at index `0` or at the end (`n − m`):** returns `0` or `n − m`.
- **Overlapping / repeated occurrences** (`"sadbutsad"`, `"sad"`): returns the **first** index (`0`).
