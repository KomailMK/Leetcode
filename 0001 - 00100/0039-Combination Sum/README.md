# 39. Combination Sum

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [39. Combination Sum](https://leetcode.com/problems/combination-sum/)

## Problem

Given an array of **distinct** integers `candidates` and a target integer `target`, return all unique combinations of `candidates` whose chosen numbers sum to `target`. The same number from `candidates` may be chosen an **unlimited** number of times.

**Constraints:** `1 ≤ candidates.length ≤ 30`, `2 ≤ candidates[i] ≤ 40`, all elements of `candidates` are distinct, `1 ≤ target ≤ 40`.

## Approach

**Suffix-reachability bitset DP (`r2`) + zero-dead-end DFS.**

Standard backtracking explores many partial sums that can never be completed by the remaining candidates. Because `target ≤ 40`, every reachable subset sum fits inside a **single 41-bit integer**:

1. **Isolate 1-element solutions up front:** Check if `target ∈ candidates` (emitting `[target]`), then keep only sorted candidates `< target` and `≤ target − nums[0]`. Every remaining valid combination uses **at least 2 elements**.
2. **Precompute exact ≥2-element suffix reachability (`r2[i]`):** Sweep right-to-left using binary-doubling unbounded knapsack bit shifts so bit `s` of `r2[i]` is `1` iff sum `s` can be formed using **2 or more** elements from `nums[i:]`.
3. **Zero-waste DFS:**
   - Emit 2-element completions (`path + [c, rem − c]`) directly via an `O(1)` bit test on `cand_mask`, saving an entire level of leaf recursion.
   - Recurse into `_dfs(i, rem − c, ...)` **only** when `r2[i]` already has bit `rem − c` set — guaranteeing that **every recursive call produces at least one valid combination**.

## Code Walkthrough

### 1. Filtering, trimming, and `n ≤ 2` closed forms

```python
nums = [c for c in candidates if c < target]
if len(nums) != len(candidates) and target in candidates:
    ans_append([target])
if not nums:
    return ans

nums.sort()
c0 = nums[0]
if c0 + c0 > target:
    return ans

limit = target - c0
if nums[-1] > limit:
    del nums[_bisect_right(nums, limit) :]
```
- Any candidate `> target − c0` can never pair even with the smallest candidate `c0`, so `bisect_right` slices that tail off.
- Dedicated non-recursive fast paths then solve `n == 1` (single divisibility check `target % c0 == 0`) and `n == 2` (a simple loop subtracting multiples of `c1` and testing `rem % c0 == 0`).

### 2. Right-to-left suffix reachability bitsets

```python
half_t = target >> 1
r1 = 1
cand_mask = 0
i = n - 1
while nums[i] > half_t:
    b = _bits[nums[i]]
    cand_mask |= b
    r1 |= b
    i -= 1
```
- Candidates `> target // 2` cannot combine with any element in `nums[i:]` (since all of `nums[i:]` exceed `target / 2`), so their `r2` mask is `0`; they only register in `cand_mask` and `r1` (where bit `0` of `r1` represents the empty sum `0`).

```python
full = _full[target]
r2 = [0] * (i + 2)
r2_mask = 0
while i >= 0:
    c = nums[i]
    cand_mask |= _bits[c]
    s = c
    while s <= target:
        r1 |= (r1 << s) & full
        s <<= 1
    r2_mask |= ((r1 ^ 1) << c) & full
    r2[i] = r2_mask
    i -= 1
```
- **Binary doubling (`s = c, 2c, 4c, …`):** Propagates unlimited copies of `c` into `r1` in `O(log(target / c))` bitwise shifts instead of `target // c` steps. After this loop, `r1` holds every sum `0 … target` formable by `0` or more elements from `nums[i:]`.
- **`((r1 ^ 1) << c) & full`:** `r1 ^ 1` clears bit `0` (excluding the empty subset so at least **one** element is already chosen), and shifting left by `c` adds one more copy of `c` — yielding every sum formable using `c` plus `≥ 1` element from `nums[i:]`! OR-ing into `r2_mask` gives `r2[i]`: all sums formable by `≥ 2` elements from `nums[i:]`.
- Notice `r2` is allocated with length `i + 2`, leaving a trailing **`0` sentinel** at the end so iteration stops without an `i < len(r2)` bounds check.

### 3. Lookahead DFS (`_dfs`)

```python
b_rem = _bits[rem]
while (m := r2[i]) & b_rem:
    c = nums[i]
    nxt = rem - c
    b_nxt = _bits[nxt]
    if cand_mask & b_nxt:
        ans_append(path + [c, nxt])
    if m & b_nxt:
        path_append(c)
        _dfs(i, nxt, nums, r2, cand_mask, path, path_append, path_pop, ans_append)
        path_pop()
    i += 1
```
- **Loop guard (`r2[i] & b_rem`):** Since `r2[i]` is monotonic (fewer sums remain reachable as `i` increases) and ends with `0`, the loop terminates the instant no `≥ 2`-element combination in `nums[i:]` can sum to `rem` (which also guarantees `2 · c ≤ rem`, i.e., `nxt ≥ c`).
- **Direct 2-element emission (`cand_mask & b_nxt`):** Because `nxt ≥ c`, if `nxt` is a candidate in `nums`, it lies at some index `≥ i`, so `path + [c, nxt]` is immediately a valid non-decreasing combination!
- **Guaranteed-productive recursion (`m & b_nxt`):** Recurses with `c` appended **only** if `nxt` can still be split into `≥ 2` elements from `nums[i:]`.

### Worked Example (`candidates = [2, 3, 5]`, `target = 8`)

1. `nums = [2, 3, 5]`, `half_t = 4`. `5 > 4` sets bit `5` in `cand_mask` and `r1 = {0, 5}`.
2. `i = 1` (`c = 3`): `r1` becomes `{0, 3, 5, 6, 8}`; `(r1 \ {0}) + 3 ≤ 8` → `{6, 8}` → `r2[1] = {6, 8}`.
3. `i = 0` (`c = 2`): `r1` becomes `{0, 2, 3, 4, 5, 6, 7, 8}`; `r2[0] = {4, 5, 6, 7, 8}`; `r2 = [{4..8}, {6,8}, 0]`.
4. Top-level scan for `target = 8`:
   - `i = 0` (`c = 2`, `nxt = 6`): `6 ∉ cand_mask`; `6 ∈ r2[0]` → `_dfs(0, rem=6, path=[2])`:
     - `c = 2, nxt = 4`: `4 ∉ cand_mask`; `4 ∈ r2[0]` → `_dfs(0, rem=4, path=[2,2])` → `c = 2, nxt = 2 ∈ cand_mask` → emits **`[2, 2, 2, 2]`**.
     - `c = 3, nxt = 3`: `3 ∈ cand_mask` → emits **`[2, 3, 3]`**; `3 ∉ r2[1]` → no recursion!
   - `i = 1` (`c = 3`, `nxt = 5`): `5 ∈ cand_mask` → emits **`[3, 5]`**; `5 ∉ r2[1]` → no recursion!
   - `i = 2`: `r2[2] = 0` → loop stops.

Output: `[[2, 2, 2, 2], [2, 3, 3], [3, 5]]` with **zero** wasted recursive calls ✓

## Complexity

| Time | Auxiliary Space |
|------|-----------------|
| `O(n log n + n log T + K · n)` | `O(n + T / c₀)` |

`T = target ≤ 40`, `c₀ = min(candidates) ≥ 2`, and `K` is the number of valid combinations returned (`K ≤ 150` by problem guarantee). Bitset operations are `O(1)` word ops for `T ≤ 40`.

## Edge Cases

- **`target < min(candidates)` or `target == 1`:** `nums` is empty (`candidates[i] ≥ 2`), returns `[]`.
- **`target` itself in `candidates`:** captured before filtering (`[target]`), while multi-element combinations summing to `target` are found via `r2`.
- **No valid combinations** (e.g. `candidates = [3, 5]`, `target = 4`): `r2[0]` lacks bit `4`, so `_dfs` is never even entered.
