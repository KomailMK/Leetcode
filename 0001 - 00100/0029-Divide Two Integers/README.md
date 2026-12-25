# 29. Divide Two Integers

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [29. Divide Two Integers](https://leetcode.com/problems/divide-two-integers/)

## Problem

Divide `dividend` by `divisor` **without** using multiplication (`*`), division (`/`, `//`), or modulo (`%`). The integer quotient must **truncate toward zero** (drop its fractional part) and be clamped to the 32-bit signed integer range `[-2³¹, 2³¹ − 1]`.

**Constraints:** `-2³¹ ≤ dividend, divisor ≤ 2³¹ − 1`, `divisor ≠ 0`.

## Approach

**Count multiples in `O(1)` with `len(range(...))`.**

For positive magnitudes `A = |dividend|` and `B = |divisor|`, the truncated quotient `⌊A / B⌋` equals the count of non-zero multiples of `B` that do not exceed `A`:

```
B, 2B, 3B, …, kB ≤ A
```

In Python, `range(start, stop, step)` is a **lazy arithmetic-progression object**:
- Constructing it uses `O(1)` time and memory (it stores only `start`, `stop`, and `step`, never materializing the sequence).
- `len(range(...))` computes the exact element count in `O(1)` inside CPython's C implementation (`compute_range_length`), while the Python code itself uses only unary `-`, `+ 1`, and `- 1`.

Handling the four sign combinations explicitly ensures truncation **toward zero** (unlike Python's floor division, which rounds toward `−∞`) and catches the single 32-bit overflow case up front.

## Code Walkthrough

```python
def divide(self, dividend: int, divisor: int, _len=len, _range=range) -> int:
```
`len` and `range` are bound as default arguments so they resolve via fast local-variable lookups.

### 1. Negative dividend (`dividend < 0`)

```python
if dividend < 0:
    if divisor < 0:
        if divisor == -1 and dividend == -2147483648:
            return 2147483647
        return _len(_range(divisor, dividend - 1, divisor))
    return -_len(_range(-divisor, dividend - 1, -divisor))
```
- **32-bit overflow guard:** The only input pair whose mathematical quotient falls outside `[-2³¹, 2³¹ − 1]` is `-2³¹ / -1 = +2³¹`, which clamps to `2147483647`.
- **Both negative (`divisor < 0`):** `_range(divisor, dividend - 1, divisor)` steps **downward** through negative multiples `divisor, 2·divisor, … ≥ dividend` (using `dividend - 1` as the exclusive stop so `dividend` itself is included when divisible). Its length is the positive quotient, computed without ever negating `dividend = -2³¹`.
- **Negative ÷ positive (`divisor > 0`):** `-divisor` makes the step negative so the downward progression `_range(-divisor, dividend - 1, -divisor)` counts `⌊|dividend| / divisor⌋`, and the leading `-` negates that magnitude — truncating toward zero (e.g. `-7 / 3` → `_range(-3, -8, -3)` represents `[-3, -6]` → `-2`).

### 2. Non-negative dividend (`dividend ≥ 0`)

```python
if divisor < 0:
    return -_len(_range(-divisor, dividend + 1, -divisor))
return _len(_range(divisor, dividend + 1, divisor))
```
- **Non-negative ÷ negative (`divisor < 0`):** `-divisor > 0` steps **upward** through `_range(-divisor, dividend + 1, -divisor)` up to `dividend` inclusive, and the result is negated.
- **Both positive (`divisor > 0`):** `_range(divisor, dividend + 1, divisor)` represents `divisor, 2·divisor, … ≤ dividend`, and its length is the quotient.

## Complexity

| Time | Space |
|------|-------|
| `O(1)` | `O(1)` |

Both `range(...)` creation and `len(range(...))` execute in constant time and constant memory.

## Edge Cases

- **Overflow (`-2147483648 / -1`):** explicitly clamped to `2147483647`.
- **`-2147483648 / 1`:** `_range(-1, -2147483649, -1)` has length `2147483648` → returns `-2147483648` (requires 64-bit Python so `len()` / `Py_ssize_t` exceeds `2³¹ − 1`, which holds on LeetCode's 64-bit runtime).
- **`dividend = 0`:** `_range(|divisor|, 1, |divisor|)` is empty since `|divisor| ≥ 1`, returning `0`.
- **`|dividend| < |divisor|`:** the range is empty, returning `0` (not `-1`).
- **Divisor `-2147483648`:** if `dividend = -2147483648`, returns `1`; for any `dividend ≥ 0`, `_range(2147483648, dividend + 1, 2147483648)` is empty and returns `0`.
