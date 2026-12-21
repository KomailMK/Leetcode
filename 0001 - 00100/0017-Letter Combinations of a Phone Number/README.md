# 17. Letter Combinations of a Phone Number

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)

## Problem

Given a string of digits from `2` to `9`, return every letter combination the number could represent on a telephone keypad (`2 → abc`, `3 → def`, …, `9 → wxyz`). The combinations can be returned in any order.

**Constraints:** up to 4 digits, each in `'2'–'9'`.

## Approach

**A Cartesian product computed in C.** The combinations are exactly the Cartesian product of the letter groups of the digits. For example, `"23"` → `"abc" × "def"`. `itertools.product` generates this product natively, so no recursion or backtracking code is needed.

## Code Walkthrough

### Keypad mapping

```python
_KEYPAD = {
    "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
    "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
}
```
This dictionary is built once at import time.

### Solution

```python
def letterCombinations(
    self, digits: str,
    _get=_KEYPAD.__getitem__, _product=product,
    _join="".join, _map=map, _list=list,
) -> List[str]:
    if not digits:
        return []
    return _list(_map(_join, _product(*_map(_get, digits))))
```
The expression is evaluated from the inside out:

1. `_map(_get, digits)`: each digit becomes its letter string. For `"23"`, that gives `"abc", "def"`.
2. `_product(*...)`: the Cartesian product yields tuples `('a','d'), ('a','e'), …, ('c','f')`.
3. `_map(_join, ...)`: each tuple is joined into a string: `"ad", "ae", …`.
4. `_list(...)`: the lazy pipeline is collected into the result list.

All of these steps are C-level builtins. The default arguments bind the bound methods and builtins (`__getitem__`, `"".join`, `map`, `list`, `product`) as **locals**, which avoids repeated global and attribute lookups.

**Example:** `"23"` → `["ad","ae","af","bd","be","bf","cd","ce","cf"]`

## Complexity

| Time | Space |
|------|-------|
| `O(4ⁿ · n)` | `O(4ⁿ · n)` |

There are up to `4ⁿ` combinations (when every digit is `7` or `9`), each of length `n`. The output alone takes this much space.

## Edge Cases

- **Empty input:** returns `[]`. Without this guard, `product()` with no arguments would yield one empty tuple and produce `[""]`.
- **Single digit** (`"2"`): `["a", "b", "c"]`.
- **Four-letter keys** (`7`, `9`): handled by the mapping.
