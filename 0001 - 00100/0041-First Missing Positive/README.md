# 41. First Missing Positive

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/)

## Problem

Given an unsorted integer array `nums`, return the smallest positive integer (`≥ 1`) that is not present in `nums`.

**Constraints:** `1 ≤ nums.length ≤ 10⁵`, `-2³¹ ≤ nums[i] ≤ 2³¹ − 1`.

## Approach

**C-level membership pre-checks, hash-set deduplication, a Gauss-sum dense shortcut, and `itertools.filterfalse` probing.**

While the textbook `O(1)`-space algorithm performs cyclic in-place swaps in Python, CPython executes native C set, min/max/sum, and `itertools` loops substantially faster without mutating the input:

1. **Direct C list scans for `1` and `2`:** `1 not in nums` and `2 not in nums` scan the underlying C pointer array and return immediately whenever either small integer is missing, avoiding set allocation altogether.
2. **Small distinct count (`m ≤ 64`):** After building `s = set(nums)` (`m = len(s)`), small sets use a minimal `while i in s` loop starting at `3`.
3. **Pigeonhole & Gauss-sum shortcut for dense `[1..m]` / `[1..m+1]` inputs:** The worst case for upward probing (`3, 4, 5, …`) occurs when `nums` contains almost every integer from `1` to `m`. Checking `min(nums) == 1` and `max(nums) ∈ {m, m + 1}` resolves full permutations (`m + 1`) and single-gap ranges (`hi·(hi + 1)/2 − sum`) purely in C with **zero** upward set probes.
4. **C-level iterator probe fallback:** `next(filterfalse(s.__contains__, count(3)))` runs the upward membership scan `3, 4, 5, …` inside C until the first missing integer is found.

## Code Walkthrough

### 1. Fast exits for `1`, `2`, and `3`

```python
if 1 not in nums:
    return 1
if 2 not in nums:
    return 2

s = _set(nums)
m = len(s)
if m == 2:
    return 3
```
If both `1` and `2` are in `nums` and `len(s) == 2`, `s` must be `{1, 2}`, so the answer is `3`.

### 2. Small distinct-set loop (`m ≤ 64`)

```python
if m <= 64:
    i = 3
    while i in s:
        i += 1
    return i
```
For at most 64 distinct values, a simple local `while` loop runs at most 63 iterations without `itertools` object construction overhead.

### 3. Dense `[1..m]` and single-hole `[1..m+1]` shortcut

```python
if (m in s or (m + 1) in s) and _min(nums) == 1:
    hi = _max(nums)
    if hi == m:
        return m + 1
    if hi == m + 1:
        total = _sum(nums) if m == len(nums) else _sum(s)
        return ((hi * (hi + 1)) >> 1) - total
```
- The `O(1)` guard `m in s or (m + 1) in s` avoids calling `min(nums)` when the values are nowhere near a dense `1..m` permutation.
- When `min(nums) == 1`, all `m` distinct elements of `s` are positive integers `≥ 1`:
  - **`hi == m`:** `m` distinct integers in `[1, m]` must be `{1, 2, …, m}`, so the first missing positive is `m + 1`.
  - **`hi == m + 1`:** `m` distinct integers in `[1, m + 1]` leave **exactly one** missing value, given by `((hi · (hi + 1)) >> 1) − sum`. When `nums` has no duplicates (`m == len(nums)`), `sum(nums)` sums the contiguous list array directly instead of iterating the hash table `s`.

### 4. C-level `filterfalse` + `count` scan

```python
return _next(_filterfalse(s.__contains__, _count(3)))
```
For arrays with negatives, zeros, or large outliers, `count(3)` generates `3, 4, 5, …` in C and `filterfalse` calls the bound C method `s.__contains__` until the first absent positive integer is yielded to `next()`.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

The first missing positive is at most `m + 1 ≤ n + 1`, so every path performs `O(n)` work.

> **Note:** LeetCode's prompt specifies `O(1)` auxiliary space (achievable via in-place index-bucketing swaps). This solution intentionally trades `O(n)` hash-set space to run pure C primitives without mutating `nums`.

## Edge Cases

- **Missing `1` (e.g. `[7, 8, 9]` or `[-5, 0]`):** returns `1` on the first line without building a set.
- **Contiguous `[1, 2, …, n]`:** handled in C by the `hi == m` pigeonhole check, returning `n + 1`.
- **Contiguous `[1, 2, …, n + 1]` missing one large value (with or without duplicates):** handled in C by the Gauss-sum branch (`sum(nums)` or `sum(s)`).
- **Negatives, zeros, and `±2³¹` extremes:** ignored naturally by `3, 4, …` upward probing.
