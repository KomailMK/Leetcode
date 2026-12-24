# 22. Generate Parentheses

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)

## Problem

Given `n` pairs of parentheses, return every combination of well-formed parentheses.

**Constraints:** `1 ≤ n ≤ 8`.

## Approach

**Bottom-up dynamic programming with a cache shared across calls.** Every valid string with `i` pairs can be decomposed in exactly one way as

```
"(" + A + ")" + B      where A has j pairs, B has i − 1 − j pairs, j = 0 … i − 1
```

Here `A` is the content of the **first** balanced group and `B` is everything after it. Building `dp[i]` from the smaller levels therefore produces every string **exactly once**, with no validity checks and no backtracking.

Optimizations:

- **Class-level memo (`_DP`):** the levels computed so far persist across test cases, so later calls only compute the levels they are missing.
- **Special cases for small parts:** the cases where `A` or `B` has at most one pair use a single list comprehension or a `map`, without a nested loop.
- **C-level string building:** `map(prefix.__add__, y)` concatenates a fixed prefix onto a list of suffixes inside C.

## Code Walkthrough

### Shared memo

```python
_DP = [[""], ["()"]]

def generateParenthesis(self, n: int, _dp=_DP) -> list[str]:
    for i in range(len(_dp), n + 1):
```
`_dp[k]` holds every valid string with `k` pairs. `_dp` is a mutable class attribute bound as a default argument, so it is built once and keeps growing across calls. The loop only computes the levels that are not cached yet. While level `i` is being built, `_dp` has length `i`.

### Assembling level `i` (one block per split `j`)

```python
prev = _dp[-1]                                   # dp[i-1]
cur = [f"({a})" for a in prev]                   # j = i-1:  "(" A ")"       (B empty)
extend = cur.extend
extend(map("()".__add__, prev))                  # j = 0:    "()" + B        (A empty)
```

```python
if i > 2:
    dp2 = _dp[-2]                                # dp[i-2]
    extend(map("(())".__add__, dp2))             # j = 1:    "(())" + B      (A = "()")
    if i > 3:
        extend([f"({a})()" for a in dp2])        # j = i-2:  "(" A ")()"     (B = "()")
```
- `j = 1` has only one possible `A`, namely `"()"`, which gives the fixed prefix `"(())"`.
- `j = i − 2` has only one possible `B`, namely `"()"`. When `i = 3`, this is the same split as `j = 1`, so it only runs for `i > 3` to avoid duplicates.

```python
for j in range(2, i - 2):                        # general splits j = 2 … i-3
    y = _dp[~j]                                  # _dp[-(j+1)] = dp[i-1-j]  → B
    if len(y) > 4:
        for a in _dp[j]:
            extend(map(f"({a})".__add__, y))     # C-level concat over many B's
    else:
        extend([f"({a}){b}" for a in _dp[j] for b in y])

_dp.append(cur)
```
- `~j` equals `-(j + 1)`. With `len(_dp) = i`, this selects `dp[i − 1 − j]`, which is exactly the size `B` needs.
- If there are many suffixes, mapping a fixed prefix over them in C is faster. For few suffixes, a single comprehension has less overhead.
- Together, the blocks cover every `j` from `0` to `i − 1` exactly once.

### Return a copy

```python
return _dp[n][:]
```
The caller gets a shallow copy, so changes to the returned list can't corrupt the shared cache.

### Worked Example (`n = 3`)

| Split `j` | Rule | Strings |
|-----------|------|---------|
| `j = 2` | `"(" A ")"`, A ∈ dp[2] | `((()))`, `(()())` |
| `j = 0` | `"()" + B`, B ∈ dp[2] | `()(())`, `()()()` |
| `j = 1` | `"(())" + B`, B ∈ dp[1] | `(())()` |

There are 5 strings, which matches the Catalan number C₃ = 5 ✓

## Complexity

| Time | Space |
|------|-------|
| `O(n · Cₙ)` on the first call; `O(Cₙ)` per call once cached | `O(n · Cₙ)` |

`Cₙ = (2n)! / ((n+1)! · n!)` is the n-th Catalan number (1430 for `n = 8`). Each generated string has length `2n`. The memo stores every level up to the largest `n` requested.

## Edge Cases

- **`n = 1`:** already in the memo, so `["()"]` is returned without running the loop.
- **Small `i` (2, 3):** the range checks (`i > 2`, `i > 3`, `range(2, i − 2)`) collapse so that no split is counted twice.
- **Repeated or decreasing `n` across calls:** served from the cache.
- **Output order:** grouped by split rather than lexicographic. LeetCode accepts any order.
