# 31. Next Permutation

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [31. Next Permutation](https://leetcode.com/problems/next-permutation/)

## Problem

Rearrange `nums` **in place** into the lexicographically next greater permutation of its elements. If no larger permutation exists (the array is sorted in non-increasing order), rearrange it into the lowest possible order (sorted ascending).

**Constraints:** `1 ≤ nums.length ≤ 100`, `0 ≤ nums[i] ≤ 100`.

## Approach

**Right-to-left pivot scan with an `O(1)` tail-swap fast path and C-level slice reversal.**

The classic next-permutation algorithm finds the rightmost ascent `nums[i] < nums[i + 1]`, swaps `nums[i]` with the smallest element to its right that exceeds it, and reverses the suffix `nums[i + 1:]`. This implementation optimizes the hot cases for CPython:

1. **Last-pair fast path (`nums[-2] < nums[-1]`):** In roughly half of all permutations, the last two elements already form an ascent. Swapping them finishes immediately in `O(1)` without entering any loop.
2. **Carried neighbor (`prev`):** Because `nums[-2] ≥ nums[-1]` is already established when the fast path doesn't fire, the backward scan starts at `i = n − 3` and carries `prev = nums[i + 1]` in a local variable to avoid re-indexing on every step.
3. **C-level suffix reversal:** `nums[i + 1 :] = nums[:i:-1]` reverses the suffix in C rather than stepping two pointers in Python.

## Code Walkthrough

### Trivial length & `O(1)` tail swap

```python
n = len(nums)
if n < 2:
    return

prev = nums[-2]
last = nums[-1]
if prev < last:
    nums[-2] = last
    nums[-1] = prev
    return
```
If the final two elements satisfy `nums[-2] < nums[-1]`, the rightmost ascent is at `n − 2`; swapping them gives the next permutation immediately.

### Pivot scan, successor swap, and suffix reversal

```python
i = n - 3
while i >= 0:
    cur = nums[i]
    if cur < prev:
        j = n - 1
        while (v := nums[j]) <= cur:
            j -= 1
        nums[i] = v
        nums[j] = cur
        nums[i + 1 :] = nums[:i:-1]
        return
    prev = cur
    i -= 1
```
1. **Find pivot `i`:** Walk left from `n − 3` until `cur = nums[i] < prev` (`nums[i + 1]`). Everything in `nums[i + 1:]` is non-increasing.
2. **Find successor `j`:** Scan left from `n − 1` until `v = nums[j] > cur`. Because `nums[i + 1:]` is non-increasing, the first value exceeding `cur` from the right is the **smallest** value in the suffix greater than `cur`.
3. **Swap and reverse suffix:** Swapping `nums[i]` and `nums[j]` preserves the non-increasing order of `nums[i + 1:]`. Reversing that suffix via `nums[:i:-1]` (which steps backward from the end and stops before index `i`) turns it into ascending order — the lexicographically smallest tail.

### Wrap-around to the smallest permutation

```python
nums.reverse()
```
If no ascent exists anywhere, `nums` is completely non-increasing (the largest permutation). `list.reverse()` flips it in place in C to ascending order.

**Example:** `nums = [1, 3, 5, 4, 2]`
- `prev = 4 ≥ last = 2` → fast path skipped.
- `i = 2` (`5 ≥ 4`) → `i = 1` (`cur = 3 < prev = 5`): pivot is `i = 1` (`3`).
- Scan from right for `> 3`: `j = 4` (`2 ≤ 3`) → `j = 3` (`v = 4 > 3`).
- Swap indices `1` and `3`: `[1, 4, 5, 3, 2]`.
- Reverse suffix after index `1`: `[1, 4, 2, 3, 5]` ✓

## Complexity

| Time | Extra Space |
|------|-------------|
| `O(n)` worst case (`O(1)` when `nums[-2] < nums[-1]`) | `O(n)` for `nums[:i:-1]` (`O(1)` on the fast path and full reverse) |

For `n ≤ 100`, the temporary reversed slice of at most `99` references is tiny and faster in CPython than a pure-Python two-pointer reversal loop.

## Edge Cases

- **Single element (`[1]`):** returns unchanged (`n < 2`).
- **Strictly descending (`[3, 2, 1]`):** no pivot found; `nums.reverse()` produces `[1, 2, 3]`.
- **Duplicate values (`[1, 5, 1]` or `[2, 3, 1, 3, 3]`):** strict `<` for the pivot and `<=` when skipping non-successors ensure duplicates are never swapped uselessly and the suffix stays non-increasing before reversal.
