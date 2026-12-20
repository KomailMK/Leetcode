# 4. Median of Two Sorted Arrays

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)

## Problem

Given two sorted arrays `nums1` (size `m`) and `nums2` (size `n`), return the median of the combined sorted data. The required runtime is `O(log(m + n))`.

**Constraints:** `0 ≤ m, n ≤ 1000`, `1 ≤ m + n ≤ 2000`, `-10⁶ ≤ nums[i] ≤ 10⁶`.

## Approach

**Binary search for a partition.** Picture cutting both arrays into a left part and a right part so that:

- the left side holds `half = ⌈(m + n) / 2⌉` elements in total: `i` from `nums1` and `j = half - i` from `nums2`;
- every element on the left is `≤` every element on the right.

Once such a cut is found, the median comes straight from the boundary values:

- **odd total:** `max(left side)`
- **even total:** `(max(left side) + min(right side)) / 2`

Choosing `i` fixes `j`, so we only need to binary-search `i` over the **shorter** array.

## Code Walkthrough

### Setup

```python
if len(nums1) > len(nums2):
    nums1, nums2 = nums2, nums1

m, n = len(nums1), len(nums2)
total = m + n
half = (total + 1) >> 1
half_m1 = half - 1
```
- Swapping makes `nums1` the shorter array. This limits the search to `O(log min(m, n))` and keeps `j = half - i` inside `[0, n]`.
- `(total + 1) >> 1` is `⌈total / 2⌉`, computed with a bit shift. For an odd total, the left side gets the extra element (the median).
- `half_m1` is computed once so the loop doesn't recompute `half - 1`.

### Binary search (lower bound)

```python
lo, hi = 0, m
while lo < hi:
    i = (lo + hi) >> 1
    if nums1[i] < nums2[half_m1 - i]:
        lo = i + 1
    else:
        hi = i
```
This finds the **smallest** `i` with `nums1[i] ≥ nums2[j - 1]`, where `j = half - i`, so `nums2[half_m1 - i]` is `nums2[j - 1]`.

- If `nums1[i] < nums2[j - 1]`, the cut in `nums1` is too far left, so it moves right.
- Taking the *smallest* such `i` also guarantees `nums1[i - 1] < nums2[j]`, because `i - 1` failed the test.

These two inequalities together are exactly the condition for a valid partition. Only one comparison is made per step.

### Left maximum

```python
i = lo
j = half - i

if i == 0:
    max_left = nums2[j - 1]
elif j == 0:
    max_left = nums1[i - 1]
else:
    a, b = nums1[i - 1], nums2[j - 1]
    max_left = a if a > b else b
```
The boundary cases (one array contributes nothing to the left side) are handled with explicit branches instead of `±infinity` sentinels. A conditional expression replaces the `max()` call.

```python
if total & 1:
    return float(max_left)
```
For an odd total (`total & 1` is an odd/even check), the median is the left maximum.

### Right minimum (even total)

```python
if i == m:
    min_right = nums2[j]
elif j == n:
    min_right = nums1[i]
else:
    a, b = nums1[i], nums2[j]
    min_right = a if a < b else b

return (max_left + min_right) * 0.5
```
The right side mirrors the left side's logic. Multiplying by `0.5` produces the float average.

## Complexity

| Time | Space |
|------|-------|
| `O(log(min(m, n)))` | `O(1)` |

## Edge Cases

- **One array empty** (`m = 0`): the loop is skipped, `i = 0`, and the median comes entirely from `nums2`.
- **All of `nums1` on the left** (`i = m`) or **none of it** (`i = 0`): covered by the explicit boundary branches.
- **Duplicates across the arrays:** the `<` vs `≥` comparison still yields a valid partition.
- **Odd vs even totals:** decided by `total & 1`.
