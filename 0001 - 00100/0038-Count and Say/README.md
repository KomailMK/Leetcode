# 38. Count and Say

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [38. Count and Say](https://leetcode.com/problems/count-and-say/)

## Problem

The **count-and-say** sequence is defined by `countAndSay(1) = "1"`, and for `n > 1`, `countAndSay(n)` is the run-length encoding (RLE) of `countAndSay(n − 1)` — reading off the length and digit of each maximal contiguous group (e.g. `"1"` → `"11"` → `"21"` → `"1211"` → `"111221"`). Given `n`, return the `n`-th term.

**Constraints:** `1 ≤ n ≤ 30`.

## Approach

**Exploit Conway's bounded-run theorem with a pure-C `replace` + `translate` pipeline.**

Starting from `"1"`, the look-and-say sequence has two structural invariants:

1. **No digit greater than `'3'` ever appears:** Getting `'4'` would require `"1111"`, `"2222"`, or `"3333"`, which could only arise if the previous term described the *same* digit in two adjacent count-digit pairs (e.g. `"2111"` read as two `'1'`s then one `'1'`), contradicting maximal run-length encoding.
2. **`"333"` never appears either:** The first time `"333"` could appear, two adjacent `'3'`s in it would have to be a `(count=3, digit=3)` pair — meaning `"333"` already existed in the *previous* term, impossible by induction from `"1"`.

Every maximal run in every term is therefore one of just **8 fixed patterns**: `"111"`, `"11"`, `"222"`, `"22"`, `"33"`, `"1"`, `"2"`, `"3"`. Replacing the five multi-character runs with temporary single-letter tokens via `str.replace` and expanding all eight single-character tokens simultaneously via `str.translate` performs an entire RLE step in **six C string passes with zero inner Python character loops**.

## Code Walkthrough

### Translation table (built once at import time)

```python
_TRANS = str.maketrans(
    {
        "1": "11",  # single '1' -> "one 1"
        "2": "12",  # single '2' -> "one 2"
        "3": "13",  # single '3' -> "one 3"
        "a": "31",  # "111"      -> "three 1s"
        "b": "21",  # "11"       -> "two 1s"
        "d": "32",  # "222"      -> "three 2s"
        "e": "22",  # "22"       -> "two 2s"
        "h": "23",  # "33"       -> "two 3s"
    }
)
```
`str.maketrans` builds a character-to-string lookup table consumed directly by `str.translate` in C.

### Iterative RLE pipeline

```python
class Solution:
    def countAndSay(self, n: int, _trans=_TRANS) -> str:
        s = "1"
        for _ in range(n - 1):
            s = (
                s.replace("111", "a")
                .replace("11", "b")
                .replace("222", "d")
                .replace("22", "e")
                .replace("33", "h")
                .translate(_trans)
            )
        return s
```
- **Greedy longest-first replacement:** `"111"` is replaced before `"11"` (and `"222"` before `"22"`). Since no run of length `≥ 4` can exist, `"111"` and `"11"` partition every run of `'1'`s cleanly:
  - `"1"` → untouched (`"1"`)
  - `"11"` → `"b"`
  - `"111"` → `"a"`
- **Disjoint letter placeholders (`a, b, d, e, h`):** Using ASCII letters ensures earlier replacements are never matched or broken by subsequent `.replace(...)` calls on digits.
- **Single-pass expansion (`.translate(_trans)`):** Maps every remaining single digit and placeholder letter to its two-character `<count><digit>` output in one C pass.

### Worked Example (`n = 4 → 5`, `"1211"` → `"111221"`)

| Stage | String | Explanation |
|-------|--------|-------------|
| Start (`n = 4`) | `"1211"` | `1`, `2`, `11` |
| `.replace("11", "b")` | `"12b"` | pair of `1`s collapsed to token `b` |
| `.translate(_trans)` | `"111221"` | `'1'→"11"`, `'2'→"12"`, `'b'→"21"` ✓ |

Next step (`n = 5 → 6`): `"111221"` → `"ae1"` (`"111"→"a"`, `"22"→"e"`) → `.translate` → `"312211"` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(Lₙ)` | `O(Lₙ)` |

`Lₖ` is the length of the `k`-th term (`L₃₀ = 4462`). Because `Lₖ` grows exponentially by Conway's constant (`λ ≈ 1.303577`), the total work across steps `1 … n` is `O(L₁ + L₂ + … + Lₙ) = O(Lₙ)`.

## Edge Cases

- **`n = 1`:** `range(0)` does not execute; returns `"1"` immediately.
- **Adjacent runs of the same digit cannot merge across replacements:** placeholders separate runs, and `.translate` expands all tokens simultaneously without cascading.
- **Maximum constraint (`n = 30`):** produces the 4,462-character result in 29 C-level iterations.
