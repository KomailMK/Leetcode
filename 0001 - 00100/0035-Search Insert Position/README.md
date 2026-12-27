# 35. Search Insert Position

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/)

## Problem

Given a sorted array of **distinct** integers `nums` and a `target` value, return the index of `target` if it is found. Otherwise, return the index where `target` would be inserted to keep the array sorted. Required runtime: `O(log n)`.

**Constraints:** `1 ≤ nums.length ≤ 10⁴`, `-10⁴ ≤ nums[i], target ≤ 10⁴`, `nums` contains distinct integers sorted in ascending order.

## Approach

**Delegate directly to C-accelerated `bisect.bisect_left`.**

`bisect_left(nums, target)` returns the leftmost insertion point `i` such that every element in `nums[:i]` is strictly less than `target` and every element in `nums[i:]` is `≥ target`:

- When `target` exists in `nums` (and all values are distinct), `nums[i] == target`, so `i` is its exact index.
- When `target` is absent, `i` is the exact sorted insertion index.

CPython implements `bisect.bisect_left` in C (`_bisect`), executing the entire `O(log n)` loop natively without Python bytecode per iteration.

## Code Walkthrough

```python
from bisect import bisect_left


class Solution:
    def searchInsert(
        self, nums: list[int], target: int, _bisect_left=bisect_left
    ) -> int:
        return _bisect_left(nums, target)
```

- **`_bisect_left=bisect_left`:** Binds the C function to a default parameter so the method body resolves it with a fast local lookup (`LOAD_FAST`) rather than a module-global lookup (`LOAD_GLOBAL`).
- **`_bisect_left(nums, target)`:** Performs binary search over `[0, len(nums)]` in C and returns the lower-bound index directly.

## Complexity

| Time | Space |
|------|-------|
| `O(log n)` | `O(1)` |

## Edge Cases

- **`target` smaller than every element:** returns `0`.
- **`target` larger than every element:** returns `len(nums)`.
- **`target` matches the first or last element:** returns `0` or `len(nums) − 1`.
- **Single-element array:** returns `0` if `target ≤ nums[0]`, else `1`.
