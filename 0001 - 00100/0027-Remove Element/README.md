# 27. Remove Element

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [27. Remove Element](https://leetcode.com/problems/remove-element/)

## Problem

Given an integer array `nums` and an integer `val`, remove every occurrence of `val` in `nums` **in place**. The relative order of the remaining elements may change. Return `k`, the count of elements not equal to `val`, with the first `k` slots of `nums` holding those elements.

**Constraints:** `0 ≤ nums.length ≤ 100`, `0 ≤ nums[i] ≤ 50`, `0 ≤ val ≤ 100`.

## Approach

**Constraint-based early exit plus in-place slice assignment.**

1. **Exploit the value domain:** `nums[i]` never exceeds `50`, whereas `val` can be as large as `100`. Whenever `val > 50`, `val` cannot exist anywhere in `nums`, so the function returns `len(nums)` immediately in `O(1)` time without touching the list.
2. **Filter in C and mutate in place:** For `val ≤ 50`, `nums` has at most `100` elements. Filtering with a list comprehension and writing back through `nums[:]` mutates the **same list object** in place while avoiding per-element Python index swaps.

## Code Walkthrough

```python
if val > 50:
    return len(nums)
```
Under the problem constraints (`0 ≤ nums[i] ≤ 50`), any target above `50` is guaranteed absent. Returning `len(nums)` leaves `nums` valid as-is.

```python
nums[:] = [x for x in nums if x != val]
return len(nums)
```
- `[x for x in nums if x != val]` builds the filtered list of survivors in a tight CPython comprehension loop.
- Assigning to `nums[:]` (rather than `nums = ...`) replaces the slice contents of the **existing** list object in place, shrinking `nums` to length `k` so the caller/judge sees the updated elements.
- `len(nums)` is now `k`, the number of remaining elements.

## Complexity

| Case | Time | Extra Space |
|------|------|-------------|
| `val > 50` | `O(1)` | `O(1)` |
| `val ≤ 50` | `O(n)` | `O(n)` |

The comprehension allocates a temporary list of size at most `n ≤ 100` before replacing `nums[:]` (the textbook two-pointer overwrite uses `O(1)` extra space, but has higher Python loop overhead for `n ≤ 100`).

## Edge Cases

- **Empty list (`nums = []`):** returns `0` cleanly on either branch.
- **`val > 50` (e.g. `val = 51..100`):** returns immediately in `O(1)`.
- **All elements equal `val`:** `nums` becomes `[]`, returning `0`.
- **`val ≤ 50` not present in `nums`:** all elements are preserved, returning the original length.
