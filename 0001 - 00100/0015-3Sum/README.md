# 15. 3Sum

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [15. 3Sum](https://leetcode.com/problems/3sum/)

## Problem

Given an integer array `nums`, return every **unique** triplet `[a, b, c]` of elements at different indices with `a + b + c = 0`. The answer must not contain duplicate triplets.

**Constraints:** `3 ≤ nums.length ≤ 3000`, `-10⁵ ≤ nums[i] ≤ 10⁵`.

## Approach

**Work on distinct values, split the triplets into shapes, and search each shape separately.**

Instead of the usual sort plus two pointers, the solution counts the distinct values with `Counter`. Every zero-sum triplet has exactly one of these shapes:

| Shape | Example | How it is found |
|-------|---------|-----------------|
| `[0, 0, 0]` | – | `count[0] ≥ 3` |
| `[x, x, −2x]` (two equal values) | `[-1, -1, 2]` | `count[x] ≥ 2` and `−2x` exists |
| `[−x, 0, x]` | `[-3, 0, 3]` | set intersection of negative and positive magnitudes |
| 1 negative + 2 **distinct** positives | `[-6, 1, 5]` | pair-sum search |
| 2 **distinct** negatives + 1 positive | `[-4, -1, 5]` | mirror of the previous shape |

Each triplet belongs to exactly one shape, so the result has **no duplicates and needs no deduplication step**.

For the last two shapes, the problem reduces to: *for each target magnitude `t`, find all pairs `a < b` in a sorted set with `a + b = t`.* The solution picks one of two strategies at runtime:

- **Bitset convolution** for dense inputs: one big-integer AND finds every pair for a target at once.
- **Hash lookup** for sparse inputs: walk the candidates `a < t/2` and test `t − a` in a set.

## Code Walkthrough

### 1. Count, classify, and collect duplicate shapes

```python
counts = _Counter(nums)
neg = []  # magnitudes of negative values
pos = []

for x, c in counts.items():
    if x < 0:
        ax = -x
        neg_append(ax)
        if c >= 2 and (ax << 1) in counts:
            append([x, x, ax << 1])
    elif x > 0:
        pos_append(x)
        if c >= 2 and -(x << 1) in counts:
            append([-(x << 1), x, x])
    elif c >= 3:
        append([0, 0, 0])
```
- Negatives are stored as **positive magnitudes** so both sides can use the same search logic.
- `<< 1` is a fast doubling (`2x`).
- All shapes with repeated values are emitted during this single pass.

```python
if not neg or not pos:
    return res
neg.sort()
pos.sort()
```
With no negatives or no positives, only `[0,0,0]` is possible, and it has already been handled.

### 2. `[−x, 0, x]` via set intersection

```python
if 0 in counts:
    common = (set(neg).intersection(pos) if len(neg) <= len(pos)
              else set(pos).intersection(neg))
    for x in common:
        append([-x, 0, x])
```
The set is built from the smaller list, and the intersection runs in C.

### 3. One negative + two distinct positives (`t = a + b`, `a < b`)

**Pruning the search space with binary search:**

```python
t_lo = _bisect_left(neg, pos[0] + pos[1])
t_hi = _bisect_right(neg, pos[-2] + pos[-1])
```
A target `t` must lie between the smallest and largest sums of two distinct positives.

```python
p_end = _bisect_right(pos, neg[t_hi - 1] - pos[0])
t_hi = _bisect_right(neg, pos[p_end - 2] + pos[p_end - 1], t_lo, t_hi)
```
A positive larger than `max_t − pos[0]` can never be part of a pair, so `pos` is trimmed to `pos[:p_end]`. The upper target bound is then tightened again using the trimmed list.

**Strategy A: bitset convolution** (chosen when there are `≥ 16` targets, `≥ 32` positives, and the values are dense enough: `M ≤ 400 · p_end`)

```python
M = pos[p_end - 1]
# mask:     bit x       is set for every positive x
# rev_mask: bit (M - x) is set for every positive x
for t in neg[t_lo:t_hi]:
    base = (t >> 1) + 1                      # smallest b with b > t/2
    m = (mask >> base) & (rev_mask >> (M - t + base))
```
After the shifts, **bit `k`** of each operand means:
- `mask >> base`: the value `b = base + k` exists.
- `rev_mask >> (M − t + base)`: the value `t − base − k = t − b` exists.

So bit `k` of `m` is set exactly when both `b` and `a = t − b` exist, with `b > t/2 > a`. One AND tests every candidate pair for this target at C speed.

```python
    while m:
        lsb = m & -m                         # isolate lowest set bit
        b = b_off + lsb.bit_length()         # b_off = base - 1 → b = base + k
        append([nt, t - b, b])
        m -= lsb
```
This loop extracts each set bit, which is one triplet per bit.

**Strategy B: hash lookup** (for sparse inputs)

```python
pos_set = set(pos[:p_end])
for t in neg[t_lo:t_hi]:
    lo = _bisect_left(pos, t - M, 0, p_end)       # partner must be ≤ M
    hi = _bisect_left(pos, (t + 1) >> 1, lo, p_end)  # a < t/2 strictly
    for p1 in pos[lo:hi]:
        if t - p1 in pos_set:
            append([nt, p1, t - p1])
```
The candidates for the smaller element are restricted to `[t − M, ⌈t/2⌉)`. The strict upper bound excludes `a = b`, which was already handled as a duplicate shape.

### 4. Two distinct negatives + one positive

This block is the mirror image of step 3, with the roles of `neg` and `pos` swapped: each positive `t` is the target, and the pairs come from negative magnitudes. The results are emitted as `[-b, b - t, t]` (or `[n1 - t, -n1, t]`) so that each triplet is in ascending order.

### Worked Examples

**Full run:** `nums = [-1, 0, 1, 2, -1, -4]`

| Step | Result |
|------|--------|
| Counting | `-1:2, 0:1, 1:1, 2:1, -4:1` → emits `[-1, -1, 2]` (since `count[-1] ≥ 2` and `2` exists) |
| Lists | `neg = [1, 4]`, `pos = [1, 2]` |
| `[−x, 0, x]` | `{1, 4} ∩ {1, 2} = {1}` → `[-1, 0, 1]` |
| 1 neg + 2 pos | `t ∈ [1+2, 1+2] = [3, 3]`, but no magnitude in `neg` equals `3` → skip |
| 2 neg + 1 pos | `t ∈ [1+4, 1+4] = [5, 5]`, but no positive equals `5` → skip |

**Output:** `[[-1, -1, 2], [-1, 0, 1]]`

**Bitset step in isolation:** `pos = {1, 2, 3, 4, 5}` (`M = 5`), target `t = 6`

- `base = 6 // 2 + 1 = 4`
- `mask >> 4` → bit 0 = value 4 ✓, bit 1 = value 5 ✓
- `rev_mask >> (5 − 6 + 4 = 3)` → bit 0 = value 2 ✓, bit 1 = value 1 ✓
- `m = 0b11` → `b = 4` (pair `2 + 4`) and `b = 5` (pair `1 + 5`) → triplets `[-6, 2, 4]` and `[-6, 1, 5]`. The pair `3 + 3` is correctly excluded.

## Complexity

| | Time | Space |
|---|------|-------|
| Counting + sorting | `O(n + u log u)` | `O(u)` |
| Hash strategy (worst case) | `O(u²)` | `O(u)` |
| Bitset strategy | `O(T · M / w)` | `O(M)` bits |

`u` is the number of distinct values, `T` the number of targets, `M` the largest value in the trimmed range, and `w` the machine word size. The overall worst case is `O(n²)`, the same as the classic two-pointer method, with a much smaller constant in practice.

## Edge Cases

- **All zeros:** only `[0, 0, 0]`, emitted during counting.
- **Only positives or only negatives:** returns early after counting.
- **Heavy duplicates** (`[-2, -2, ..., 4]`): `Counter` collapses them, and the duplicate shapes are emitted once.
- **No valid targets:** the `bisect` range is empty, so the whole pair search is skipped.
