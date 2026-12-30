# 45. Jump Game II

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/)

## Problem

You start at index `0` of a 0-indexed array `nums` of length `n`, where `nums[i]` is the maximum forward jump length from index `i`. Return the **minimum** number of jumps needed to reach the last index `n − 1` (guaranteed reachable).

**Constraints:** `1 ≤ nums.length ≤ 10⁴`, `0 ≤ nums[i] ≤ 1000`, `n − 1` is always reachable.

## Approach

**Greedy BFS level intervals `[l, r]` with global-max backward pruning on large arrays.**

In the standard `O(n)` greedy BFS, `[l, r]` is the contiguous range of indices reachable in `jumps` steps, and the next range is `[r + 1, best]` where `best = max_{i ∈ [l, r]} (i + nums[i])`.

On large arrays (`n > 65`), scanning every index in `[l, r]` is often unnecessary once we know the **global maximum jump length** `M = max(nums[:end])`:

- Start each layer at its **rightmost** index `r`, which already gives `best = r + nums[r]`.
- Because no index anywhere can jump further than `M`, any index `i ≤ best − M` satisfies `i + nums[i] ≤ (best − M) + M = best` — it can **never** improve `best`!
- In particular, if `nums[r] ≥ M − 1`, even `i = r − 1` can reach at most `(r − 1) + M ≤ r + nums[r] = best`, so **the entire `[l, r − 1]` scan is skipped in `O(1)`**!
- Otherwise, scanning **backward** from `r − 1` down to `stop = max(best − M, l − 1)` tightens `stop` dynamically whenever a larger `best` is discovered.

## Code Walkthrough

### 1. Trivial 0-jump and 1-jump cases

```python
end = _len(nums) - 1
if not end:
    return 0

r = nums[0]
if r >= end:
    return 1
```
Single-element arrays require `0` jumps; if `nums[0]` already reaches `end`, `1` jump suffices.

### 2. Small arrays (`end ≤ 64`): Direct level BFS

```python
if end <= 64:
    jumps = 1
    l = 1
    while True:
        best = r + nums[r]
        if best >= end:
            return jumps + 1
        if l < r:
            for i in _range(l, r):
                reach = i + nums[i]
                if reach > best:
                    best = reach
                    if best >= end:
                        return jumps + 1
        l = r + 1
        r = best
        jumps += 1
```
For short arrays, checking `r + nums[r]` first often exits immediately without scanning `[l, r)`, and avoids the extra `max(nums)` setup pass.

### 3. Large arrays (`end > 64`): Global-max backward pruning

```python
last = nums.pop()
M = _max(nums)
nums.append(last)
if M == 1:
    return end
```
- Temporarily popping `nums[-1]` computes `M = max(nums[:end])` in C without allocating a slice or letting an unused large value at `nums[end]` inflate `M`.
- If `M == 1`, every jump advances by exactly `1`, so the answer is `end` in `O(n)` C time.

```python
M1 = M - 1
jumps = 1
l = 1
while True:
    v = nums[r]
    best = r + v
    if best >= end:
        return jumps + 1
    if l < r and v < M1:
        stop = best - M
        if stop < l:
            stop = l - 1
        i = r - 1
        need = v + 1
        while i > stop:
            if nums[i] > need:
                need = nums[i]
                best = i + need
                if best >= end:
                    return jumps + 1
                ns = best - M
                if ns > stop:
                    stop = ns
            i -= 1
            need += 1
    l = r + 1
    r = best
    jumps += 1
```
- **`need` threshold:** At `i = r − 1`, `nums[i]` must exceed `need = v + 1` (`nums[i] ≥ v + 2`) to beat `best = r + v`. Moving `i` one step further left requires `+1` extra jump length just to break even (`need += 1`), replacing `i + nums[i] > best` addition with a single comparison `nums[i] > need`.
- **Dynamic `stop` tightening:** Whenever `nums[i] > need`, `best` increases to `i + nums[i]` and `stop` advances to `max(stop, best − M)`, cutting off the leftward scan early.

### Worked Example (Backward Pruning)

Suppose `M = 10` and the current BFS window is `[l = 15, r = 24]`:
- If `nums[24] = 9` (`v = 9 ≥ M − 1`): `best = 33`, and `v < M1` is `False` → **0 elements** of `[15..23]` are scanned!
- If `nums[24] = 4`: `best = 28`, `stop = 28 − 10 = 18` (indices `15..18` can at best reach `18 + 10 = 28`, already skipped!). Scanning backward:
  - `i = 23` (`need = 5`): suppose `nums[23] = 8 > 5` → `best = 31`, `need = 8`, and `stop` tightens to `31 − 10 = 21`! Now only `i = 22` remains to check (`need = 9`), finishing a 10-element window in **2 comparisons**.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(1)` |

The intervals `[l, r]` partition `[1, end)` disjointly, so each index is visited at most once (and frequently skipped altogether). `pop()` / `append()` restores `nums` unchanged in `O(1)` space.

## Edge Cases

- **Single element (`[0]`):** `end == 0` returns `0` immediately.
- **First jump reaches the end (`[5, 1, 1, 1]`):** `r >= end` returns `1`.
- **All `1`s (`[1] * 10000`):** `M == 1` returns `9999` after one C `max()` pass with zero Python loop iterations.
- **Zeros inside `nums` (`[2, 3, 0, 1, 4]`):** zeros simply have `nums[i] == 0 ≤ need` (or `best = r + 0` forcing backward scan to pick an earlier non-zero jumper).
