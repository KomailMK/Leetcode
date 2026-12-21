# 16. 3Sum Closest

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [16. 3Sum Closest](https://leetcode.com/problems/3sum-closest/)

## Problem

Given an integer array `nums` and an integer `target`, find three elements at different indices whose sum is closest to `target`, and return that sum. Each input has exactly one closest sum.

**Constraints:** `3 ≤ nums.length ≤ 500`, `-1000 ≤ nums[i] ≤ 1000`, `-10⁴ ≤ target ≤ 10⁴`.

## Approach

**Sort, prune with binary search, then enumerate every 3-element sum with a bitset DP.**

The values are small (`|nums[i]| ≤ 1000`), so any 3-element sum falls in a range of only a few thousand. The set of achievable sums can therefore be stored as the **bits of one Python big integer**, and all of them can be computed with shift and OR operations:

- `b1`: all sums of **1** element
- `b2`: all sums of **2** elements
- `b3`: all sums of **3** elements

The answer is the set bit of `b3` nearest to the target bit, found with C-level `bit_length()`.

Before the DP runs, the array is **trimmed** to the elements that could possibly appear in the best triplet.

## Code Walkthrough

### 1. Sort and handle the boundaries

```python
nums.sort()
n = len(nums)

s_min = nums[0] + nums[1] + nums[2]
if target <= s_min:
    return s_min
s_max = nums[-3] + nums[-2] + nums[-1]
if target >= s_max:
    return s_max
```
If the target lies outside the range of possible sums, the closest sum is the nearest extreme.

### 2. Trim elements that can never win

```python
lo_idx = _bisect_right(nums, target - nums[-2] - nums[-1], 0, n - 2)
lo = lo_idx - 1 if lo_idx > 1 else 0
if lo and nums[lo] + nums[-2] + nums[-1] == target:
    return target
```
**Lower trim:** every element at an index `< lo` is small enough that any triplet using it sums to at most `nums[lo] + nums[-2] + nums[-1] ≤ target`. That triplet is itself a candidate and is at least as close, so the smaller elements can be dropped. An exact hit returns immediately.

```python
hi_idx = _bisect_left(nums, target - nums[lo] - nums[lo + 1], lo + 2, n)
if hi_idx < n:
    if nums[lo] + nums[lo + 1] + nums[hi_idx] == target:
        return target
    hi = hi_idx + 1
else:
    hi = n
```
**Upper trim (mirror):** any triplet containing an element past `hi_idx` sums to at least `nums[lo] + nums[lo + 1] + nums[hi_idx] ≥ target`, which is dominated by that candidate. Only `nums[lo:hi]` is kept.

### 3. Bitset DP over shifted values

```python
mn = nums[lo]
t = target - 3 * mn
b1 = b2 = b3 = 0
prev = mn - 1
cnt = 0

for v in (nums[lo:hi] if lo or hi < n else nums):
    if v == prev:
        cnt += 1
        if cnt > 3:
            continue
    else:
        prev = v
        cnt = 1
    x = v - mn
    b3 |= b2 << x
    b2 |= b1 << x
    b1 |= 1 << x
```
- **Shift by `mn`:** every value becomes `x = v − mn ≥ 0`, so it can serve as a bit position. A 3-sum shifts by `3·mn`, which is why the target becomes `t = target − 3·mn`.
- **Update order `b3 → b2 → b1`:** each `b_k` is extended using the *previous* `b_{k−1}`, so every element is used at most once (the same idea as iterating a 0/1 knapsack in reverse).
- **Skip copies beyond the third:** a triplet can use at most 3 equal values, so more copies add nothing.
- The array is only sliced when trimming actually removed something.

### 4. Find the nearest achievable sum

```python
above = b3 >> t
if above & 1:
    return target
d_up = (above & -above).bit_length() - 1
d_down = t - (b3 & ((1 << t) - 1)).bit_length() + 1
return target + d_up if d_up < d_down else target - d_down
```
- **Exact match:** bit `t` is set.
- **`d_up`:** `above & -above` isolates the lowest set bit at or above `t`, and its position is the distance to the nearest sum above.
- **`d_down`:** masking keeps only the sums below `t`. Their highest bit is `bit_length() − 1`, and the distance is `t − that`.
- The closer of the two wins. The trimming guarantees that both a sum above and a sum below always exist at this point.

### Worked Example

`nums = [-1, 2, 1, -4]`, `target = 1`

1. Sorted: `[-4, -1, 1, 2]`; `s_min = −4`, `s_max = 2`, so the target is inside the range.
2. Trim: `lo = 0`, `hi = n`, so nothing is removed.
3. `mn = −4`, `t = 1 + 12 = 13`; the shifted values `x` are `0, 3, 5, 6`.

| v | x | b1 (bits) | b2 (bits) | b3 (bits) |
|---|---|-----------|-----------|-----------|
| -4 | 0 | {0} | {} | {} |
| -1 | 3 | {0,3} | {3} | {} |
| 1 | 5 | {0,3,5} | {3,5,8} | {8} |
| 2 | 6 | {0,3,5,6} | … | {8,9,11,14} |

4. `b3` bits `{8, 9, 11, 14}` → real sums `{−4, −3, −1, 2}`. Bit 13 is not set.
   - `d_up = 14 − 13 = 1`
   - `d_down = 13 − 11 = 2`
   - **Result:** `1 + 1 = 2` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(n log n + n · V / w)` | `O(V)` bits |

`V ≤ ~6000` is the range of shifted 3-sums and `w` is the machine word size. Each DP step is a constant number of big-integer shifts and ORs over `V` bits. In practice this is much faster than the `O(n²)` two-pointer scan.

## Edge Cases

- **Target outside the range of all sums:** returns `s_min` or `s_max` immediately.
- **Exact match found while trimming:** returns `target` before the DP runs.
- **Many duplicates:** copies beyond the third are skipped.
- **Negative values:** handled by shifting all values by `mn`.
