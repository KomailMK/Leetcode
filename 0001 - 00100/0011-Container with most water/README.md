# 11. Container With Most Water

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/)

## Problem

Given an array `height` where `height[i]` is the height of a vertical line at position `i`, choose two lines that, together with the x-axis, form a container holding the most water. Return that maximum area, `min(height[l], height[r]) · (r − l)`.

**Constraints:** `2 ≤ n ≤ 10⁵`, `0 ≤ height[i] ≤ 10⁴`.

## Approach

**Two pointers with two pruning rules.** Start with the widest container (`l = 0`, `r = n − 1`) and always move the **shorter** side inward. Moving the taller side can never help, because the width shrinks and the height stays limited by the shorter line.

The solution adds two optimizations to the standard algorithm:

1. **Global upper bound:** no container can be taller than `max(height)`. Once `max_h · (r − l) ≤ res`, no remaining container can beat the current best, so the loop stops early.
2. **Skip non-improving lines:** after moving a pointer, any line that is not taller than the one just left behind can only produce a smaller area. Those lines are skipped in a tight inner loop, without computing their areas.

## Code Walkthrough

```python
l = 0
r = len(height) - 1
res = 0
max_h = max(height)
lh = height[0]
rh = height[r]
```
`lh` and `rh` cache the current boundary heights to avoid repeated list indexing.

```python
while l < r:
    if max_h * (r - l) <= res:
        break
```
**Early exit:** even the tallest possible line at the current width cannot beat `res`.

```python
    if lh < rh:
        area = lh * (r - l)
        if area > res:
            res = area
        while l < r and height[l] <= lh:
            l += 1
        lh = height[l]
```
The left side is shorter, so it limits the area:
1. Compute the area with `lh` as the height.
2. Move `l` right past every line `≤ lh`, since none of them can do better.
3. Cache the new left height.

```python
    else:
        area = rh * (r - l)
        if area > res:
            res = area
        while l < r and height[r] <= rh:
            r -= 1
        rh = height[r]

return res
```
The right side is shorter (or the sides are equal), so the same logic runs from the right. When the sides are equal, moving either one is safe.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(1)` |

Each pointer only moves inward, so the two together take at most `n` steps. The pruning lowers the constant factor, not the asymptotic bound.

## Edge Cases

- **Two elements:** one area computation, then the pointers meet.
- **All zeros:** `max_h = 0`, so the early-exit check fires immediately and returns `0`.
- **Equal heights at both ends:** the `else` branch moves the right pointer.
- **Strictly increasing or decreasing heights:** the inner skip loops handle the long monotonic runs quickly.
