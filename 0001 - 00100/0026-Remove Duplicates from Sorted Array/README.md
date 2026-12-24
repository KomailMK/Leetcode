# 26. Remove Duplicates from Sorted Array

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)

## Problem

Given an integer array `nums` sorted in non-decreasing order, remove the duplicates **in place** so that each unique value appears once, keeping the original order. Return `k`, the number of unique values; the first `k` elements of `nums` must hold them.

**Constraints:** `1 ≤ nums.length ≤ 3 · 10⁴`, `-100 ≤ nums[i] ≤ 100`, `nums` is sorted in non-decreasing order.

## Approach

**A hybrid strategy chosen by input size.**

| Case | Strategy | Why |
|------|----------|-----|
| All values equal | return `1` | `nums[0] == nums[-1]` in a sorted array means one distinct value |
| `n ≤ 512` | `dict.fromkeys` deduplication in C | for small arrays, one C-level pass beats any Python loop |
| `n > 512` | **jump between runs with `bisect_right`** | the values lie in `[-100, 100]`, so there are at most **201** distinct values; big arrays consist of long runs of duplicates that binary search skips in `O(log n)` each |

Instead of the classic two-pointer scan, which visits all `n` elements in Python, the large case runs only **`k` iterations** (one per distinct value).

## Code Walkthrough

### All values equal

```python
v = nums[0]
last = nums[-1]
if v == last:
    return 1
```
In a sorted array, equal first and last elements mean every element is the same.

### Small arrays: `dict.fromkeys`

```python
if len(nums) <= 512:
    nums[:] = _fromkeys(nums)
    return len(nums)
```
- `dict.fromkeys(nums)` keeps the first occurrence of each value, and dictionaries **preserve insertion order**, so the keys come out sorted and unique.
- `nums[:] = ...` replaces the contents of **the same list object**, which keeps the change in place for the judge. The list shrinks to exactly the `k` unique values.

### Large arrays: bisect over the runs

```python
k = 1
i = 0
while True:
    i = _bisect_right(nums, v, i + 1)
    v = nums[i]
    nums[k] = v
    k += 1
    if v == last:
        return k
```
- `bisect_right(nums, v, i + 1)` finds the first index whose value is greater than `v`, which is the start of the next run, in `O(log n)`.
- That value is written to slot `k`, and `k` advances.
- The loop stops once the newest unique value equals `last`, since no larger values exist. That check also guarantees the search always finds a next run (`i` stays within bounds).
- **Why the writes don't break the binary search:** the writes go to index `k ≤ i`, while each search starts at `i + 1`. The searched part of the array is never modified, so it stays sorted.

**Example** (assuming the large-array path): `[0,0,1,1,1,2,2,3,3,4]`

| Iteration | `bisect_right` → `i` | New `v` | Write | `k` |
|-----------|----------------------|---------|-------|-----|
| 1 | 2 | 1 | `nums[1] = 1` | 2 |
| 2 | 5 | 2 | `nums[2] = 2` | 3 |
| 3 | 7 | 3 | `nums[3] = 3` | 4 |
| 4 | 9 | 4 (= last) | `nums[4] = 4` | **5** ✓ |

## Complexity

| Path | Time | Extra Space |
|------|------|-------------|
| `n ≤ 512` | `O(n)` | `O(n)` (temporary dict) |
| `n > 512` | `O(k log n)` with `k ≤ 201` | `O(1)` |

## Edge Cases

- **Single element:** `nums[0] == nums[-1]`, so the result is `1`.
- **All duplicates:** returns `1` immediately.
- **All values distinct:** the small path keeps every element; the large path runs `n` iterations of `O(log n)` each (in practice, `n > 201` distinct values can't occur under the constraints).
- **Negative values:** comparisons and binary search work the same way.
