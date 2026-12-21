# 18. 4Sum

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [18. 4Sum](https://leetcode.com/problems/4sum/)

## Problem

Given an integer array `nums` and an integer `target`, return every **unique** quadruplet `[a, b, c, d]` of elements at different indices with `a + b + c + d = target`.

**Constraints:** `1 ≤ nums.length ≤ 200`, `-10⁹ ≤ nums[i] ≤ 10⁹`, `-10⁹ ≤ target ≤ 10⁹`.

## Approach

**A sweep-line meet-in-the-middle over the distinct values.**

Write every quadruplet in sorted order as `a ≤ b ≤ c ≤ d`, made of a **left pair** `(a, b)` and a **right pair** `(c, d)`. The solution sweeps over the distinct value `c` in ascending order and keeps a hash map `lp`:

> `lp[sum] → a` holds every left pair `(a, b)` with `b < c` (inserted in earlier iterations), keyed by `a + b`.

At each `c`, every quadruplet whose third value is `c` falls into exactly one of two partitions:

| Partition | Shape | How it is found |
|-----------|-------|-----------------|
| **1** | `a ≤ b < c ≤ d` | right pair `(c, c)` or `(c, d > c)` → look up `target − c − d` in `lp` |
| **2** | `a ≤ b = c ≤ d` | `b` and `c` are two copies of `c` → handled directly with counts and a set |

Because the partitions don't overlap and each left pair is stored once, **every quadruplet is produced exactly once**, with no deduplication pass.

Binary search (`bisect`) and running bounds on the pair sums prune almost all useless work.

## Code Walkthrough

### 1. Setup and global pruning

```python
counts = _Counter(nums)
m = len(counts)
if m == 1:
    x = nums[0]
    return [[x, x, x, x]] if (x << 2) == target else []

u = sorted(counts)
min_left = (u_first << 1) if counts[u_first] >= 2 else u_first + u[1]
max_right = (u_last << 1) if counts[u_last] >= 2 else u[-2] + u_last
if (min_left << 1) > target or (max_right << 1) < target:
    return []
```
- `u` is the sorted list of **distinct** values. All the work happens on `u` and the counts.
- `min_left` and `max_right` are the smallest and largest possible pair sums. If the target lies outside `[2·min_left, 2·max_right]`, no quadruplet exists.
- `u_set = set(u) if m < n else None`: the set is only needed when some value repeats. Every code path that uses it requires `count ≥ 2`.

### 2. The sweep: `for i, c in enumerate(u)`

```python
if min_left + (c << 1) > target:
    break
```
If even the smallest left pair plus `c + c` exceeds the target, no larger `c` can work.

#### Partition 1: `a ≤ b < c ≤ d`

```python
if c_i >= 2:                               # right pair (c, c)
    need = target - (c << 1)
    if need in lp: ... append([a, need - a, c, c])

t_c = target - c                           # right pair (c, d), d > c
d_min = t_c - max_ls
d_max = t_c - min_ls
lo = _bisect_left(u, d_min, i + 1, m)
hi = _bisect_right(u, d_max, lo, m)
for d in u[lo:hi]:
    need = t_c - d
    if need in lp: ... append([a, need - a, c, d])
```
- `min_ls` and `max_ls` track the smallest and largest sums currently stored in `lp`. They limit `d` to `[t_c − max_ls, t_c − min_ls]`, which binary search turns into an index range.
- `lp` values are usually a **single int**. They become a list only when two left pairs share the same sum. The `type(val) is list` check handles both cases without allocating a list for every key.

#### Partition 2: `a ≤ b = c ≤ d` (two copies of `c` in the middle)

```python
if c_i >= 2:
    rem = target - (c << 1)
    if c_i >= 4 and rem == (c << 1):
        append([c, c, c, c])                       # c c c c
    if c_i >= 3:
        other = rem - c
        if other < c and other in u_set:
            append([other, c, c, c])               # x c c c
        elif other > c and other in u_set:
            append([c, c, c, other])               # c c c x
    # a < c < d with a + d = rem
    lo_a/hi_a = bisect range of valid a in u[:i]
    lo_d/hi_d = bisect range of valid d in u[i+1:]
    iterate the SMALLER range, test partner in u_set
```
- The cases are split by how many copies of `c` are used (4, 3, or exactly 2), and each case checks the counts it needs.
- For the `a < c < d` case, both candidate ranges are narrowed with `bisect`, and the loop runs over the **shorter** one.

#### Insert new left pairs `(a, c)` for future iterations

```python
if i < m - 2:
    nxt = u[i + 1]
    min_right = (nxt << 1) if counts[nxt] >= 2 else nxt + u[i + 2]
elif i == m - 2 and counts[u_last] >= 2:
    min_right = u_last << 1
else:
    continue

a_min = target - c - max_right
a_max = target - c - min_right
lo = _bisect_left(u, a_min, 0, i)
hi = _bisect_right(u, a_max, lo, i)
for a in u[lo:hi]:
    s = a + c
    prev = lp_setdefault(s, a)
    if prev is not a:                      # sum already present → collision
        if _type(prev) is _list: prev.append(a)
        else: lp[s] = [prev, a]
if c_i >= 2 and a_min <= c <= a_max:
    ... insert (c, c) the same way
```
- A pair `(a, c)` is useful only if some **future** right pair `(c′, d′)` with `c′ > c` can complete it. `min_right` is the smallest such future pair sum, and `max_right` is the global largest. Together they bound `a`.
- If no future right pair can exist (near the end of `u`), nothing is inserted.
- `setdefault` performs the lookup and the insert in one call. The identity check `prev is not a` detects an existing entry without a second lookup.
- `min_ls` and `max_ls` are updated as pairs are inserted, which keeps the Partition 1 bounds tight.

### Worked Example

`nums = [1, 0, -1, 0, -2, 2]`, `target = 0` → `u = [-2, -1, 0, 1, 2]`, `count[0] = 2`, `min_left = -3`, `max_right = 3`

| i | c | Partition 1 | Partition 2 | Insert into `lp` |
|---|---|-------------|-------------|------------------|
| 0 | -2 | `lp` empty | `count = 1`, skip | `a` range empty |
| 1 | -1 | `lp` empty | skip | `(-2,-1)` → `lp = {-3: -2}` |
| 2 | 0 | `(0,0)`: need `0` not in `lp`; `d ∈ [3,3]` exceeds `u_last` | `rem = 0`: `a=-2`, `2 ∈ u` → **`[-2,0,0,2]`**; `a=-1`, `1 ∈ u` → **`[-1,0,0,1]`** | `a` range empty |
| 3 | 1 | `d ∈ [2,2]`: need `-3` in `lp` → **`[-2,-1,1,2]`** | skip | no future pair → `continue` |
| 4 | 2 | `min_left + 4 > 0` → **break** | | |

**Output:** `[[-2,0,0,2], [-1,0,0,1], [-2,-1,1,2]]` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(n²)` worst case | `O(n²)` worst case |

There are `O(u²)` left pairs to insert and `O(u²)` right pairs to probe, each with O(1) average hash operations, plus `O(log u)` per `bisect`. The pruning bounds usually cut most of this work. Sorting costs `O(u log u)`. The classic sort plus two-pointer approach runs in `O(n³)`.

## Edge Cases

- **Fewer than 4 elements:** returns `[]`.
- **All values identical:** a single check of `4x == target`.
- **Target outside every possible sum:** rejected by the global bounds before the sweep.
- **Repeated values** (`[2,2,2,2,2]`, target `8`): the Partition 2 count checks give exactly one `[2,2,2,2]`.
- **Large values** (`±10⁹`): Python integers never overflow. In a fixed-width language the sums would need 64-bit integers.
- **Pair-sum collisions** (e.g. `-3 + 3 = -1 + 1`): stored as a list under one key.
