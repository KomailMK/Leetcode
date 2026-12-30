# 40. Combination Sum II

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/)

## Problem

Given a collection of integers `candidates` (which may contain **duplicates**) and a `target` number, find all **unique** combinations in `candidates` that sum to `target`. Each element in `candidates` may be used **at most once** in a combination, and the result must not contain duplicate combinations.

**Constraints:** `1 ≤ candidates.length ≤ 100`, `1 ≤ candidates[i] ≤ 50`, `1 ≤ target ≤ 30`.

## Approach

**Counting-sort frequency table, `target // 2` value partitioning, bounded-knapsack bitset lookahead, and multiplicity-grouped DFS.**

1. **Fixed-array counting & `half = target // 2` split:**
   - Counts all candidates in a 51-slot array (`O(n)`, no comparison sort) and records `[target]` immediately if `counts[target] > 0`.
   - Every remaining combination has `≥ 2` elements. Splitting values `< target` around `half = target // 2` yields:
     - **Small values `vals` (`1 … half`)** with capped multiplicities `cnts`.
     - **Large values `large` (`half + 1 … target − vals[0]`):** At most **one** value from `large` can appear in any combination (two would exceed `target`), removing `large` completely from the recursion tree!
2. **Bounded-knapsack suffix bitsets (`r1`, `r2`):**
   - Since `target ≤ 30`, all subset sums fit in a 31-bit integer.
   - `r1[i]` tracks 1-element sums available in `vals[i:]`; `r2[i]` tracks sums formable by **≥ 2 elements** from `vals[i:]` respecting multiplicities `cnts[i:]`, built via binary decomposition (`1, 2, 4, …` copies) in `O(log k)` shifts per value.
3. **Zero-dead-end multiplicity DFS:**
   - Iterates over **distinct** values `vals[i]` and tries choosing `1, 2, …, cnts[i]` copies together, so duplicate combinations are structurally impossible.
   - Emits 1-element remainders directly via `r1[i + 1]` and recurses **only** when `r2[i + 1]` guarantees a `≥ 2`-element completion exists.

## Code Walkthrough

### 1. Frequency counting, multiplicity capping, and fast paths

```python
counts = [0] * 51
for c in candidates:
    counts[c] += 1

if counts[target]:
    ans_append([target])

half = target >> 1
for v in range(1, half + 1):
    cnt = counts[v]
    if cnt:
        max_c = (target - 1) // v
        if cnt > max_c:
            if not target % v:
                ans_append([v] * (max_c + 1))
            cnt = max_c
        vals_append(v)
        cnts_append(cnt)
        total_s += v * cnt
```
- If `v` has enough copies to reach or exceed `target` (`cnt > (target − 1) // v`), a pure-`v` combination `[v] * (target // v)` is emitted immediately when `v | target`, and `cnt` is clamped to `max_c` so `v` alone never reaches `target` again.
- Early exits then handle:
  - `total_s < target and not large` (total sum of small items is too small and no large item exists),
  - `total_s == target` (all small items together form the unique small-only combination),
  - `m == 1` or `m == 2 and not large` (solved arithmetically in a single flat loop),
  - `2 · vals[0] > max_bit` (no pair of small items fits, reducing the problem to 2-sums `[target − lv, lv]`).

### 2. Bounded-knapsack suffix bitsets (`r1`, `r2`)

```python
for i in range(m - 1, -1, -1):
    v = vals[i]
    if v <= max_bit:
        if r2_m != full_ge2:
            k = cnts[i]
            r_ge1 = r1_m | r2_m
            r2_m |= (r_ge1 << v) & full
            if k > 1:
                x = ((r_ge1 | 1) << (v << 1)) & full
                rem_k = k - 2
                p = 1
                while rem_k and x:
                    take = p if p < rem_k else rem_k
                    x |= (x << (v * take)) & full
                    rem_k -= take
                    p <<= 1
                r2_m |= x
        r1_m |= _bits[v]
    r1[i] = r1_m
    r2[i] = r2_m
```
- `r_ge1 = r1_m | r2_m` holds every **non-empty** sum (`≥ 1` element) already reachable from `vals[i + 1:]`.
- **Using 1 copy of `v`:** `(r_ge1 << v) & full` adds `v` to every non-empty suffix sum, producing sums of `≥ 2` elements.
- **Using `2 … k` copies of `v`:** `((r_ge1 | 1) << 2v) & full` starts with 2 copies of `v` (including bit `0` via `| 1` because 2 copies of `v` already count as `≥ 2` elements!), and binary chunking (`take = 1, 2, 4, …` up to `k − 2`) shifts `x` to cover all multiplicities `2 … k` in `O(log k)` operations.
- **`r2_m != full_ge2` guard:** Once every sum in `[2 · v0, max_bit]` is already marked reachable, further bitset arithmetic is skipped.

### 3. Multiplicity-grouped lookahead DFS & large-item pairing

```python
while r2[i] & b_rem:
    v = vals[i]
    k = cnts[i]
    i += 1
    r1_nxt = r1[i]
    if not r1_nxt:
        ans_append(path + [v] * (rem // v))
        break
    ...
```
- **Last distinct value (`not r1_nxt`):** Since `r2[i − 1]` had bit `rem` set while no elements exist after `v`, `rem` is guaranteed to be an exact multiple of `v` within `k` copies — emitted in one line.
- **Single copy (`k == 1` or `rem - v < v`):** Tests `r1_nxt` for an immediate final element (`path + [v, rem - v]`) and recurses only if `r2_nxt` has bit `rem - v` set.
- **Multiple copies (`1 … k`):** Appends copies of `v` one by one onto `path`, checking exact hit (`rem_t == 0`), 1-element completion (`r1_nxt & b_nxt`), and `≥ 2`-element continuation (`r2_nxt & b_nxt`) at each multiplicity, then restores `del path[base:]` in one slice delete.
- **Large values (`large`):** For each `lv > target // 2`, `rem = target − lv` is matched against `r1[0]` (2-element `[rem, lv]`) and `_dfs(0, rem, ...)` (appending `lv` onto each emitted small combination), followed by `_dfs(0, target, ...)` for combinations using only `vals`.

## Complexity

| Time | Auxiliary Space |
|------|-----------------|
| `O(n + U log k + K · U)` | `O(U + target)` |

`U ≤ 15` is the number of distinct values `≤ target // 2` (since `target ≤ 30`), `k` is max multiplicity, and `K` is the number of valid combinations. All bitset operations fit in a single machine word.

## Edge Cases

- **Heavy duplicates** (`[1] * 100`, `target = 30`): counting collapses all 100 copies to `counts[1] = 100`, emits `[1] * 30` during multiplicity clamping (`cnt > 29`), and exits via `m == 1` in `O(1)`.
- **Total sum below `target`:** rejected before DP via `total_s < target and not large`.
- **All candidates `> target`:** `counts[target] == 0` and `vals` is empty, returning `[]`.
