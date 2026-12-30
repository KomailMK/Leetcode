# 42. Trapping Rain Water

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)

## Problem

Given `n` non-negative integers `height` representing an elevation map where the width of each bar is `1`, compute how much water can be trapped after raining.

**Constraints:** `1 ≤ height.length ≤ 2 · 10⁴`, `0 ≤ height[i] ≤ 10⁵`.

## Approach

**Two pointers on short arrays (`n ≤ 64`), and global-peak splitting with work-budgeted C `max`/`sum` basin jumping on large arrays (`n > 64`).**

Once the **global maximum** bar `m = max(height)` is located at index `p`:
- Every bar to the **left** of `p` is guaranteed a right wall of height `m`, so water trapped in `[0, p)` depends **only** on the running maximum from the left.
- Symmetrically, water trapped to the **right** of `p` depends **only** on the running maximum from the right.

Inside a one-sided subproblem `arr[0..end)` bounded on the right by a wall `≥ max(arr[:end])`, if the prefix peak `m' = max(arr[:end])` occurs at `idx`, then **every** bar in `(idx, end)` sits inside a flat-topped basin at water level `m'`! Its trapped water is simply

```
m' · (end − idx − 1) − sum(arr[idx + 1 : end])
```

computed in native C via `max`, `index`, and `sum`, jumping `end` straight back to `idx` across thousands of bars at once. Two safeguards guarantee strict **`O(n)` worst-case runtime** even on strictly ascending ramps (`[1, 2, 3, …]`):
1. A **5-point quartile monotonicity check** aborts jumping immediately on ascending prefixes.
2. A **linear scan budget (`2.5 · end₀`)** caps total C-scan length before falling back to a single left-to-right running-maximum pass over whatever prefix remains.

## Code Walkthrough

### 1. Small arrays (`n ≤ 64`): In-place two pointers

```python
if n <= 64:
    if n < 3:
        return 0
    l = 1; r = n - 2
    lm = height[0]; rm = height[-1]
    water = 0
    while l <= r:
        if lm <= rm:
            h = height[l]; l += 1
            if h < lm: water += lm - h
            else: lm = h
        else:
            h = height[r]; r -= 1
            if h < rm: water += rm - h
            else: rm = h
    return water
```
For `n ≤ 64`, classic inward two-pointer traversal avoids function-call and slicing overhead while using `O(1)` space.

### 2. Large arrays (`n > 64`): Global-peak decomposition

```python
m = _max(height)
if not m:
    return 0

if height[0] == m:
    if height[-1] == m:
        return n * m - _sum(height)
    return _side(height[:0:-1], n - 1)
```
- **All-zero array (`m == 0`):** returns `0` immediately.
- **Both endpoints at global max (`height[0] == m == height[-1]`):** the water level is `m` everywhere, so `n · m − sum(height)` solves the entire array in two C scans.
- **Left endpoint at global max:** only the right-to-left scan `height[:0:-1]` is needed.
- Otherwise `p = height.index(m)` splits the array into `_side(height, p)` on the left and either a single C `sum` basin (when `height[-1] == m`) or `_side(height[:p:-1], n − 1 − p)` on the right.

### 3. Work-budgeted basin jumping (`_side_water`)

```python
water = 0
budget = (end << 1) + (end >> 1)  # 2.5 * end

while end > 64:
    q = end >> 2
    if arr[0] < arr[q] < arr[q << 1] < arr[end - q] < arr[end - 1]:
        break

    m = _max(arr) if end == _len(arr) else _max(_islice(arr, end))
    if not m:
        return water

    idx = arr.index(m, 0, end)
    gap = end - idx - 1
    if gap > 1:
        water += m * gap - _sum(arr[idx + 1 : end])
    elif gap == 1:
        water += m - arr[idx + 1]

    budget -= end
    end = idx
    if budget <= 0:
        break
```
- `_islice(arr, end)` feeds `max` lazily in C without copying `arr[:end]`.
- `idx = arr.index(m, 0, end)` picks the **leftmost** occurrence of `m`, jumping past all duplicate `m` peaks and summing `(idx, end)` in one C `sum(...)`.
- Subtracting `end` from `budget` on every pass guarantees that the sum of scanned prefix lengths across the `while` loop never exceeds `2.5 · end₀ + end₀ ≤ 3.5 · n`.

```python
if end > 1:
    cur = 0
    for h in arr if end == _len(arr) else arr[:end]:
        if h < cur:
            water += cur - h
        else:
            cur = h
return water
```
Any remaining prefix (`end ≤ 64`, ascending ramp, or exhausted budget) is finished in one linear left-to-right running-max pass.

## Complexity

| Path | Time | Extra Space |
|------|------|-------------|
| `n ≤ 64` | `O(n)` | `O(1)` |
| `n > 64` | `O(n)` worst case | `O(n)` (for reversed right slice `height[:p:-1]`) |

## Edge Cases

- **Fewer than 3 bars (`n = 1, 2`):** returns `0`.
- **Flat or all-zero terrain:** `m == 0` returns `0`; flat non-zero `[5, 5, 5, 5]` hits `height[0] == m == height[-1]` → `4·5 − 20 = 0`.
- **Strictly increasing or decreasing ramp (`[1, 2, …, n]`):** global max is at an endpoint and the 5-point quartile probe immediately breaks into the single linear pass (`0` water).
- **Wide valley between tall walls:** solved in two C passes (`max` and `sum`) with zero Python loop iterations.
