# 13. Roman to Integer

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [13. Roman to Integer](https://leetcode.com/problems/roman-to-integer/)

## Problem

Convert a valid Roman numeral string to an integer. The symbols are `I, V, X, L, C, D, M`, and the subtractive pairs are `IV, IX, XL, XC, CD, CM`.

**Constraints:** `1 ≤ s.length ≤ 15`; `s` is a valid Roman numeral in the range `[1, 3999]`.

## Approach

**Split once, then use two dictionary lookups.** A Roman numeral has two parts:

- **High part** (thousands + hundreds): uses only `M`, `C`, `D`.
- **Low part** (tens + ones): **always starts** with `X`, `L`, `V` or `I`. Even `XC` (90) starts with `X`.

So `s.lstrip("MCD")` removes exactly the high part, in one C-level call. Both parts are then looked up in dictionaries that map every possible pattern to its value. The function never loops over individual characters.

## Code Walkthrough

### Lookup tables

```python
_MC = {
    "": 0, "C": 100, "CC": 200, ..., "CM": 900,
    "M": 1000, ..., "MMMCM": 3900,
}
_XI = {
    "I": 1, "II": 2, ..., "IX": 9,
    "X": 10, ..., "XCIX": 99,
}
```
- `_MC` maps all 40 thousands-plus-hundreds patterns (including `""` for numbers below 100).
- `_XI` maps all 99 tens-plus-ones patterns. `""` is not needed here (see below).
- Both are literal dictionaries built once at import time.

### Conversion

```python
class Solution:
    def romanToInt(self, s: str, _mc=_MC, _xi=_XI, _len=len) -> int:
        low = s.lstrip("MCD")
        return _mc[s[:-_len(low)]] + _xi[low] if low else _mc[s]
```
1. `low = s.lstrip("MCD")` removes all leading `M`/`C`/`D` characters, which leaves the tens and ones.
2. **If `low` is non-empty:** the high part is `s[:-len(low)]`, so the result is `_mc[high] + _xi[low]`.
3. **If `low` is empty** (e.g. `"MCM"` = 1900): the whole string is the high part, so the result is `_mc[s]`. This branch is also required because `s[:-0]` would be `""`, not `s`.
4. The default arguments (`_mc`, `_xi`, `_len`) turn globals and builtins into fast local lookups.

**Example:** `"MCMXCIV"` → `low = "XCIV"`, `high = "MCM"` → `1900 + 94 = 1994`.

## Complexity

| Time | Space |
|------|-------|
| `O(1)` | `O(1)` |

The input is at most 15 characters, and the work is one strip, one slice and two hash lookups. The tables have a fixed size of 139 entries.

## Edge Cases

- **Only a high part** (`"M"`, `"CD"`, `"MMM"`): the `else _mc[s]` branch.
- **Only a low part** (`"LVIII"` = 58): `lstrip` removes nothing, so `high = ""` and `_mc[""] = 0`.
- **`XC` after the hundreds** (`"CXC"` = 190): stripping stops at `X`, giving `high = "C"` and `low = "XC"`.
