# 33. Search in Rotated Sorted Array

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)

## Problem

An array `nums` of **distinct** integers sorted in ascending order is possibly rotated at an unknown pivot index. Given `nums` and an integer `target`, return the index of `target` if present, or `-1` otherwise. The algorithm must run in `O(log n)` time.

**Constraints:** `1 ≤ nums.length ≤ 5000`, `-10⁴ ≤ nums[i], target ≤ 10⁴`, all elements of `nums` are unique.

## Approach

**Endpoint checks, dead-zone pruning, minimal pivot binary search, and C-level `bisect_left`.**

Instead of doing multi-condition branching inside a single Python binary search loop, this solution isolates the rotation point first with a **one-comparison** loop and delegates the target search to CPython's C-implemented `bisect_left`:

1. **Check `nums[0]` and `nums[-1]` up front:** Handles boundary hits and `n ≤ 2` immediately, and guarantees any remaining match lies strictly inside `[1, n − 2]` (so `bisect_left` results never run out of bounds).
2. **Unrotated fast path (`first < last`):** Skips pivot finding completely and runs one C `bisect_left`.
3. **Dead-zone check (`last < target < first`):** In a rotated array (`first > last`), every value is either `≥ first` or `≤ last`; values strictly in `(last, first)` cannot exist and return `-1` in `O(1)`.
4. **Pivot search + single-half `bisect_left`:** Finds the rotation index `lo` (first element `≤ last`) and runs `bisect_left` on either `nums[1:lo]` (`target > first`) or `nums[lo:n − 1]` (`target < last`).

## Code Walkthrough

### Endpoints, small arrays, and unrotated arrays

```python
first = nums[0]
if target == first:
    return 0

n = len(nums)
last = nums[-1]
if target == last:
    return n - 1
if n <= 2:
    return -1

if first < last:
    if target < first or target > last:
        return -1
    i = _bisect_left(nums, target, 1, n - 1)
    return i if nums[i] == target else -1
```
- Checking `first` and `last` eliminates indices `0` and `n − 1` from all subsequent searches.
- Because `hi` in `_bisect_left` is at most `n − 1`, the returned index `i` satisfies `i ≤ n − 1`, so `nums[i]` is **always safe to index** without an `i < n` guard.

### Dead-zone rejection & pivot binary search

```python
if last < target < first:
    return -1

lo, hi = 1, n - 1
while lo < hi:
    mid = (lo + hi) >> 1
    if nums[mid] > last:
        lo = mid + 1
    else:
        hi = mid
```
- Here `first > last`, so `nums` consists of a sorted upper prefix (all `> last`) followed by a sorted lower suffix (all `≤ last`).
- The lower-bound binary search finds `lo`, the exact start index of the lower sorted suffix, using just one comparison (`nums[mid] > last`) per step.

### Search the matching sorted half in C

```python
i = (
    _bisect_left(nums, target, 1, lo)
    if target > first
    else _bisect_left(nums, target, lo, n - 1)
)
return i if nums[i] == target else -1
```
- `target == first`, `target == last`, and `last < target < first` are already handled, so either `target > first` (upper half `[1, lo)`) or `target < last` (lower half `[lo, n − 1)`).
- `_bisect_left` locates the candidate position in C, and `nums[i] == target` verifies whether `target` is present.

## Complexity

| Time | Space |
|------|-------|
| `O(log n)` | `O(1)` |

Pivot location takes `⌊log₂ n⌋` iterations, followed by one `O(log n)` C `bisect_left` call (or just one `bisect_left` call when unrotated).

## Edge Cases

- **Single-element or two-element arrays:** resolved in `O(1)` before any binary search.
- **Unrotated array (`[1, 2, 3, 4]`):** handled by the `first < last` fast path.
- **`target` falls in the rotation gap** (e.g. `nums = [4, 5, 6, 0, 1, 2]`, `target = 3`): `2 < 3 < 4` returns `-1` in `O(1)`.
- **`target` at index `0`, `n − 1`, or the pivot index `lo`:** all covered cleanly.
