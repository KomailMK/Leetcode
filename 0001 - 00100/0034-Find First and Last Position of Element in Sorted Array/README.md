# 34. Find First and Last Position of Element in Sorted Array

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

## Problem

Given an integer array `nums` sorted in non-decreasing order, return `[start, end]`, the first and last indices of `target` in `nums`. If `target` is not present, return `[-1, -1]`. Required runtime: `O(log n)`.

**Constraints:** `0 ≤ nums.length ≤ 10⁵`, `-10⁹ ≤ nums[i], target ≤ 10⁹`, `nums` is sorted in non-decreasing order.

## Approach

**C-level `bisect_left` and `bisect_right` with boundary, uniform-array, and singleton shortcuts.**

While calling both `bisect_left` and `bisect_right` blindly always works in `O(log n)`, most calls don't actually need two full-array binary searches:

- **Range & uniform guards (`O(1)`):** Empty arrays, out-of-range targets (`target < nums[0]` or `target > nums[-1]`), and all-equal arrays (`nums[0] == nums[-1]`) return without searching at all.
- **Boundary target shortcuts (`target == first` or `target == last`):** One endpoint of the answer is already known (`0` or `n − 1`), saving an entire binary search — and an adjacent neighbor check (`nums[1]` or `nums[n − 2]`) resolves single-occurrence boundary hits in `O(1)`.
- **Singleton & narrowed second search:** For interior targets (`first < target < last`), `lo = bisect_left(nums, target)` finds the start. If `nums[lo] != target` (miss) or `nums[lo + 1] != target` (unique occurrence), we return immediately after **one** binary search; otherwise `bisect_right` searches only the suffix `[lo + 2, n)`.

## Code Walkthrough

### 1. Empty, out-of-bounds, and uniform fast paths

```python
if not nums:
    return [-1, -1]

first = nums[0]
if target < first:
    return [-1, -1]
last = nums[-1]
if target > last:
    return [-1, -1]

if first == last:
    return [0, len(nums) - 1]
```
Once past these checks, we know `first ≤ target ≤ last`, `first < last`, and therefore `len(nums) ≥ 2`.

### 2. Endpoint matches (`target == first` or `target == last`)

```python
if target == first:
    if nums[1] != target:
        return [0, 0]
    return [0, _bisect_right(nums, target, 2) - 1]

if target == last:
    n1 = len(nums) - 1
    if nums[n1 - 1] != target:
        return [n1, n1]
    return [_bisect_left(nums, target, 1, n1 - 1), n1]
```
- **`target == first`:** Start is `0`. If `nums[1] != target`, end is also `0`; otherwise `nums[0]` and `nums[1]` both match, so `bisect_right` starts at `lo = 2`.
- **`target == last`:** End is `n1 = n − 1`. If `nums[n1 − 1] != target`, start is also `n1`. Otherwise `nums[n1 − 1] == target` while `nums[0] = first < target`, so the first occurrence lies in `[1, n1 − 1]` — passing `hi = n1 − 1` to `bisect_left` returns `n1 − 1` when `nums[1 : n1 − 1]` are all `< target`, or the earlier start index otherwise.

### 3. Interior target (`first < target < last`)

```python
lo = _bisect_left(nums, target)
if nums[lo] != target:
    return [-1, -1]
if nums[lo + 1] != target:
    return [lo, lo]
return [lo, _bisect_right(nums, target, lo + 2) - 1]
```
- Because `target < last`, `lo` is strictly less than `n − 1` whenever `nums[lo] == target` (since `nums[n − 1] = last > target`). Both `nums[lo]` and `nums[lo + 1]` are therefore **guaranteed in bounds** with zero length checks!
- If `nums[lo + 1] != target`, `target` occurs only once at `[lo, lo]`.
- Otherwise `lo` and `lo + 1` both equal `target`, so `bisect_right` searches only from `lo + 2` onward.

## Complexity

| Time | Space |
|------|-------|
| `O(log n)` worst case (`O(1)` on out-of-range, uniform, or singleton boundary hits) | `O(1)` |

## Edge Cases

- **Empty array (`[]`):** returns `[-1, -1]`.
- **Single element (`[5]`):** either out-of-range (`[-1, -1]`) or hits `first == last` (`[0, 0]`).
- **All elements equal `target` (`[2, 2, 2, 2]`):** `first == last` returns `[0, 3]` in `O(1)`.
- **`target` absent inside `[first, last]`:** stops after a single `bisect_left`.
- **Unique `target` anywhere in `nums`:** skips the second binary search via `nums[lo + 1] != target`.
