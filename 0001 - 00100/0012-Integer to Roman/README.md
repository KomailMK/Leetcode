# 12. Integer to Roman

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [12. Integer to Roman](https://leetcode.com/problems/integer-to-roman/)

## Problem

Convert an integer to a Roman numeral. The symbols are `I=1, V=5, X=10, L=50, C=100, D=500, M=1000`, and the subtractive forms are `IV=4, IX=9, XL=40, XC=90, CD=400, CM=900`.

**Constraints:** `1 ≤ num ≤ 3999`.

## Approach

**Precomputed lookup tables, built at import time.** Roman numerals are written digit by digit, and each decimal position has its own fixed set of 10 patterns. Instead of looping over values, the solution splits `num` into two parts:

- `num // 100` → **thousands + hundreds** (`0–39`)
- `num % 100` → **tens + ones** (`0–99`)

It then looks each part up in a precomputed tuple. The conversion is **two indexing operations and one string concatenation**.

## Code Walkthrough

### Lookup tables

```python
_MC = (
    "", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM",
    "M", "MC", ...,                        # 10–19 → 1000–1900
    ...
    "MMM", ..., "MMMCM",                   # 30–39 → 3000–3900
)
_XI = (
    "", "I", "II", ..., "IX",              # 0–9
    "X", "XI", ...,                        # 10–19
    ...
    "XC", ..., "XCIX",                     # 90–99
)
```
- `_MC[k]` is the Roman numeral for `k · 100` (40 entries).
- `_XI[k]` is the Roman numeral for `k` (100 entries).
- Both are written as **literal tuples**, so no code runs to build them.

### Conversion

```python
class Solution:
    def intToRoman(self, num: int, _mc=_MC, _xi=_XI) -> str:
        return _mc[num // 100] + _xi[num % 100]
```
- The default arguments `_mc=_MC, _xi=_XI` bind the module-level tables as **local variables**, which Python looks up faster than globals.
- **Example:** `1994` → `_mc[19] + _xi[94]` = `"MCM" + "XCIV"` = `"MCMXCIV"`.

## Alternative: Full 4000-Entry Table (commented out in `solution.py`)

```python
_MC = [m + c for m in ("", "M", "MM", "MMM")
             for c in ("", "C", "CC", ..., "CM")]
_XI = [x + i for x in ("", "X", ..., "XC")
             for i in ("", "I", ..., "IX")]
_ROMAN = [a + b for a in _MC for b in _XI]

class Solution:
    intToRoman = staticmethod(_ROMAN.__getitem__)
```
- The same two tables are generated with nested comprehensions instead of literals.
- `_ROMAN` combines them into one list where `_ROMAN[num]` is the numeral for `num` (index 0 holds the empty string).
- `intToRoman` **is** the list's `__getitem__` method, wrapped in `staticmethod`. A call becomes a single C-level list index: no Python function body, no arithmetic, no concatenation.
- The trade-off: about 4000 strings are built at import time, in exchange for the cheapest possible call.

## Complexity

| Version | Time | Space |
|---------|------|-------|
| Active (two tables) | `O(1)` | `O(1)`: 140 fixed strings |
| Alternative (full table) | `O(1)` | `O(1)`: 4000 fixed strings |

## Edge Cases

- **Exact hundreds** (`300`): `_mc[3] + _xi[0]` = `"CCC" + ""`.
- **Below 100** (`58`): `_mc[0]` is `""`, giving `"LVIII"`.
- **Maximum** (`3999`): `"MMMCM" + "XCIX"` = `"MMMCMXCIX"`.
- **Subtractive forms** (`4, 9, 40, 90, 400, 900`): already encoded in the tables.
