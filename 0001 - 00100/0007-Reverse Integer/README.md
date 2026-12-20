# 7. Reverse Integer

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [7. Reverse Integer](https://leetcode.com/problems/reverse-integer/)

## Problem

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If the reversed value falls outside the signed 32-bit range `[-2³¹, 2³¹ − 1]`, return `0`. Assume the environment cannot store 64-bit integers.

**Constraints:** `-2³¹ ≤ x ≤ 2³¹ − 1`.

## Approach

**Reverse the decimal string and check for overflow on the string.** Python's string slicing reverses the digits in a single C-level operation. The key idea is to check for overflow **before** converting back to `int`, so the code never builds a value outside the 32-bit range, as the problem requires.

- Overflow is only possible when `|x|` has **10 digits** (`|x| ≥ 10⁹`). Shorter numbers always fit after reversal.
- For two 10-digit strings, **lexicographic comparison equals numeric comparison**, so `s > "2147483647"` detects overflow without any arithmetic.

## Code Walkthrough

### Negative input

```python
if x < 0:
    s = str(x)[:0:-1]
    if x <= -1000000000 and s > "2147483647":
        return 0
    return -int(s)
```
- `str(x)[:0:-1]` walks backwards from the end and stops **before** index 0, so it reverses the digits and drops the `-` sign in one slice. For example, `"-123"` → `"321"`.
- The overflow test runs only for 10-digit magnitudes. The negative limit is `2147483648`, but a reversed value of exactly `"2147483648"` would require the input `-8463847412`, which is outside the input range. Comparing against `"2147483647"` is therefore sufficient.

### Non-negative input

```python
s = str(x)[::-1]
if x >= 1000000000 and s > "2147483647":
    return 0
return int(s)
```
This is the same logic without a sign. Leading zeros after reversal (e.g. `120` → `"021"`) are dropped by `int()`. They also compare correctly as strings because both operands have the same length.

## Complexity

| Time | Space |
|------|-------|
| `O(d)` | `O(d)` |

`d ≤ 10` is the number of digits, so this is effectively `O(1)`.

## Edge Cases

- **Trailing zeros** (`120` → `21`): `int()` removes the leading zeros after reversal.
- **Zero:** `"0"` reversed is `"0"`.
- **Overflow** (`1534236469` → reversed `9646324351` > `2³¹ − 1`): returns `0`.
- **Most negative input** (`-2147483648`): the reversed value `8463847412` overflows, so it returns `0`.
