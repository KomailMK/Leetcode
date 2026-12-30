# 43. Multiply Strings

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [43. Multiply Strings](https://leetcode.com/problems/multiply-strings/)

## Problem

Given two non-negative integers `num1` and `num2` represented as decimal strings, return their product as a decimal string. Built-in BigInteger libraries and direct string-to-integer conversion (`int(num1)`) are disallowed.

**Constraints:** `1 ≤ num1.length, num2.length ≤ 200`, `num1` and `num2` consist of digits only and contain no leading zeros except `"0"`.

## Approach

**Dictionary-parsed radix-`10⁸` limb multiplication with lazy carry propagation.**

Standard digit-by-digit multiplication performs `m · n` operations (up to `40,000` inner steps for `200 × 200` digits). Grouping every **8 decimal digits** into a single **base-`10⁸` limb** reduces a 200-digit string to at most **25 limbs**, shrinking the quadratic cross-product loop by **`8 × 8 = 64×`**:

1. **Lookup-table parsing (`_DIGITS`, no `int()`):** Precomputed dictionaries map every 1-, 2-, and 3-digit string (`"0"–"9"`, `"00"–"99"`, `"000"–"999"`) to its numeric value, assembling each 8-digit limb via three table lookups (`3 + 3 + 2` digits).
2. **Size-tiered execution:**
   - **Both `≤ 8` digits:** Single limb × single limb (`< 10¹⁶`).
   - **Short × Long (`n₁ ≤ 8 < n₂`):** Single-pass scalar-by-limb multiplication in place on `B`.
   - **Long × Long (`8 < n₁ ≤ n₂`):** Schoolbook convolution across base-`10⁸` limbs with **deferred carries** — accumulating all uncarried products `a · b` first and running `divmod(..., 10⁸)` **only once** at the end.

## Code Walkthrough

### 1. Precomputed digit tables & limb parsers

```python
_DIGITS = {str(i): i for i in range(10)}
_DIGITS.update((f"{i:02d}", i) for i in range(100))
_DIGITS.update((f"{i:03d}", i) for i in range(1000))
_PAD = ("", "0000000", "000000", "00000", "0000", "000", "00", "0")
_FMT8 = "%08d".__mod__
```
- `_parse_small(s, n)` parses `1–8` digits into a scalar integer in 1–3 dictionary lookups.
- `_parse_limbs(s, n)` pads `s` on the left to a multiple of 8 characters using `_PAD[n & 7]` and converts each 8-char slice into a base-`10⁸` limb (`d[0:3]·10⁵ + d[3:6]·10² + d[6:8]`), ordered most-significant limb first.

### 2. Zero/one identities & short-operand paths

```python
if num1 == "0" or num2 == "0":
    return "0"
if num1 == "1":
    return num2
if num2 == "1":
    return num1
```
After swapping so `n1 ≤ n2`:
- **`n2 <= 8`:** both operands fit in a single limb and multiply directly (`_str(_parse_small(...) * _parse_small(...))`).
- **`n1 <= 8 < n2`:** `a = _parse_small(num1, n1)` multiplies `B` right-to-left in place, invoking `divmod(v, 100000000)` only when `v ≥ 10⁸`.

### 3. Multi-limb convolution & single-pass carry normalization

```python
A = _parse_limbs(num1, n1)
la = _len(A)
res = [0] * (la + lb)

if lb <= 8:
    for i, a in enumerate(A):
        if a:
            k = i + 1
            for b in B:
                res[k] += a * b
                k += 1
else:
    for i, a in enumerate(A):
        if a:
            s = i + 1
            e = s + lb
            res[s:e] = _map(_add, res[s:e], _map(_mul, _repeat(a), B))
```
- Zero limbs (`if a:`) are skipped completely.
- For `lb > 8`, C-level `map(add, ..., map(mul, repeat(a), B))` vectorizes the inner accumulation loop.
- **Why deferred carries are safe:** With `n ≤ 200` (`≤ 25` limbs), each `res[k]` accumulates at most `25 × (10⁸ − 1)² < 2.5 × 10¹⁷`, well within 64-bit integer precision (`2⁶³ − 1 ≈ 9.22 × 10¹⁸`).

```python
carry = 0
for k in range(la + lb - 1, 0, -1):
    v = res[k] + carry
    if v >= 100000000:
        carry, res[k] = _divmod(v, 100000000)
    else:
        res[k] = v
        carry = 0
res[0] = carry

return _join(_map(_fmt8, res)).lstrip("0")
```
One right-to-left sweep normalizes every limb into `[0, 10⁸ − 1]`, formats each limb as an 8-digit zero-padded string via `"%08d".__mod__`, joins them, and strips leading zeros (safe because `"0"` products already returned early).

## Complexity

| Time | Space |
|------|-------|
| `O(m · n)` (with `1/64` base-`10⁸` limb factor) | `O(m + n)` |

`m = len(num1)` and `n = len(num2)`. `_DIGITS` is a fixed constant table of `10 + 100 + 1000 = 1110` entries.

## Edge Cases

- **Multiplying by `"0"` or `"1"`:** caught immediately on lines 1–6 of `multiply`.
- **8-digit boundary lengths (`7, 8, 9, 16` digits):** `_PAD[n & 7]` aligns non-multiples of 8, while multiples of 8 (`n & 7 == 0`) require no padding.
- **Internal all-zero 8-digit blocks** (e.g. `10⁸ × 10⁸`): skipped during multiplication (`if a:`) and preserved as `"00000000"` by `"%08d"` formatting.
