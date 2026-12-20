# 3. Longest Substring Without Repeating Characters

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

## Problem

Given a string `s`, return the length of the longest **substring** (a contiguous run of characters) that contains no repeated characters.

**Constraints:** `0 ≤ s.length ≤ 5 · 10⁴`; `s` contains English letters, digits, symbols and spaces.

## Approach

**Sliding window stored as a string.** We keep `window`, the current substring that has no repeats and ends at the current character. When the next character `ch`:

- **is not in the window:** append it, and the window grows.
- **is already in the window:** record the window's length as a candidate answer. Then drop everything up to and including the earlier `ch` and append the new `ch`. The result is the longest repeat-free substring ending here.

A window can never hold more distinct characters than the alphabet has, so `in`, `index` and slicing all work on a short string. This keeps the operations cheap in practice.

## Code Walkthrough

```python
window = ""
max_len = 0
```

```python
for ch in s:
    if ch in window:
        if len(window) > max_len:
            max_len = len(window)
        window = window[window.index(ch) + 1:] + ch
    else:
        window += ch
```
1. `ch in window` checks whether adding `ch` would create a repeat.
2. Before shrinking, the current window is a maximal candidate, so `max_len` is updated.
3. `window.index(ch) + 1` is the position just after the earlier copy of `ch`. Slicing from there and appending `ch` gives the new window.
4. Otherwise the window simply grows.

```python
return max(max_len, len(window))
```
`max_len` is only updated when a repeat is found, so the final window (which may be the longest one, e.g. for `"abcd"`) is compared once at the end.

**Example:** `s = "abcabcbb"`

| ch | window after | max_len |
|----|--------------|---------|
| a | `a` | 0 |
| b | `ab` | 0 |
| c | `abc` | 0 |
| a | `bca` | 3 |
| b | `cab` | 3 |
| c | `abc` | 3 |
| b | `cb` | 3 |
| b | `b` | 3 |

The result is `max(3, 1) = 3`.

## Complexity

| Time | Space |
|------|-------|
| `O(n · k)` | `O(k)` |

`k = min(n, |Σ|)` is the largest possible window size (`|Σ|` is the alphabet size, ≤ 128 for ASCII). Each step does O(k) work on the window string, so the cost is effectively linear in `n`.

## Edge Cases

- **Empty string:** the loop never runs, and the result is `max(0, 0) = 0`.
- **All identical characters** (`"bbbb"`): the window keeps resetting to `"b"`, and the result is `1`.
- **No repeats at all** (`"abcd"`): handled by the final `max(...)`.
- **Spaces and symbols:** treated like any other character.
