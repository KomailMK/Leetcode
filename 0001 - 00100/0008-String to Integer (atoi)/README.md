# 8. String to Integer (atoi)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [8. String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/)

## Problem

Implement `myAtoi(s)`, which converts a string to a signed 32-bit integer:

1. Skip leading spaces (`' '`).
2. Read an optional `+` or `-` sign.
3. Read digits until the first non-digit character or the end of the string. If no digits are read, the result is `0`.
4. Clamp the result to `[-2³¹, 2³¹ − 1]`.

**Constraints:** `0 ≤ s.length ≤ 200`; `s` contains English letters, digits, `' '`, `+`, `-` and `.`.

## Approach

**Let C-level string methods do most of the work, and cap the digit loop at 11 characters.**

- `lstrip(' ')` removes leading whitespace, and `lstrip('0')` removes leading zeros, both in C.
- After the zeros are stripped, any number with **11 or more digits** is at least `10¹⁰ > 2³¹`, so it will be clamped anyway. Reading at most 11 characters is enough to decide the result, even for a 200-digit input.
- A module-level dictionary's bound `.get` method maps characters to digit values and returns `None` for non-digits. This replaces the separate `isdigit()` check and `ord()` arithmetic.

## Code Walkthrough

### Digit lookup table

```python
_GET = {
    '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
    '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
}.get
```
This is built once at import time. `_GET(c)` returns the digit value, or `None` if `c` is not a digit.

### Whitespace and sign

```python
s = s.lstrip(' ')
if not s:
    return 0

neg = False
first = s[0]
if first == '-':
    neg = True
    s = s[1:]
elif first == '+':
    s = s[1:]
```
Only spaces are stripped, as the specification requires. At most one sign character is consumed. An input like `"+-12"` leaves `"-12"`, whose first character is not a digit, so the result is `0`.

### Digit accumulation

```python
res = 0
get = _GET
for c in s.lstrip('0')[:11]:
    if (d := get(c)) is None:
        break
    res = res * 10 + d
```
- `get = _GET` copies the global into a local variable for faster lookups inside the loop.
- `s.lstrip('0')[:11]` skips leading zeros and caps the loop at 11 iterations.
- The walrus operator (`:=`) looks up and tests the digit in one expression. The loop stops at the first non-digit character.

### Clamping

```python
if neg:
    return -2147483648 if res > 2147483648 else -res
return 2147483647 if res > 2147483647 else res
```
Values above the limit for their sign are clamped. The bounds are written as literals so nothing is computed at runtime.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

The strip and slice operations are linear in C. The Python-level digit loop runs at most 11 times.

## Edge Cases

- **Empty or all-space input:** returns `0`.
- **Leading zeros** (`"0000000000012345678"`): stripped, giving `12345678`.
- **Words before digits** (`"words 987"`): the first character is not a digit, so the result is `0`.
- **Trailing garbage** (`"4193 with words"`): parsing stops at the space, giving `4193`.
- **Overflow** (`"-91283472332"`): clamps to `-2147483648`.
- **Zeros before a sign** (`"00000-42a1234"`): after the zeros are stripped, `-` is not a digit, so the result is `0`.
- **Requires Python 3.8+** for the walrus operator.
