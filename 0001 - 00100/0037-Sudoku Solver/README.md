# 37. Sudoku Solver

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/)

## Problem

Write a program to solve a `9 × 9` Sudoku puzzle **in place** by filling the empty cells (`'.'`) so that every row, column, and `3 × 3` sub-box contains the digits `'1'–'9'` exactly once. It is guaranteed that the input board has a unique solution.

**Constraints:** `board.length == 9`, `board[i].length == 9`, `board[i][j]` is `'1'–'9'` or `'.'`, unique solution guaranteed.

## Approach

**18-bit dual-mask constraint propagation (naked singles + bit-parallel hidden singles) with MRV backtracking.**

Rather than trial-and-error guessing on cell coordinates, each of the 81 cells is represented as a single integer in `cands[0..80]` using **two 9-bit halves**:

- **Bits `0..8` (`mask & 511`):** active candidate digits (`'1' → 1`, `'2' → 2`, …, `'9' → 256`) for an **unsolved** cell (`cands[p] < 512`).
- **Bits `9..17` (`bit << 9`):** the finalized digit of a **placed** cell (`cands[p] ≥ 512`).

Shifting finalized cells into bits `9..17` makes them invisible to low-bit peer masking (`m & bit == 0` automatically!) while still preserving them for unit-completeness checks (`o >> 9`). Each search node runs a deterministic constraint-propagation loop to fixed point before branching:

1. **Incremental naked-single propagation:** Whenever a cell narrows to 1 bit, pop it from `queue`, shift it to `bit << 9`, and clear `bit` from its 20 precomputed peers — enqueuing any peer reduced to a single bit.
2. **Bit-parallel 27-unit hidden-single & contradiction sweep:** Across each row, column, and box, compute the bitwise OR (`o`) and "at-least-twice" mask (`t`) of all 9 cells in unrolled straight-line arithmetic to detect dead digits and force digits that have only one candidate cell left in the unit.
3. **Minimum Remaining Values (MRV) branching with tail reuse:** Pick an unsolved cell with the fewest candidates (stopping immediately at count `2`), branch via `cands.copy()`, and reuse the current `cands` list **in place** on the final candidate bit.

## Code Walkthrough

### 1. Import-time topology & bit tables

```python
_CHAR2BIT = {"1": 1, "2": 2, ..., "9": 256}
_SHIFT2CHAR = {1 << (i + 9): str(i + 1) for i in range(9)}
_POPCNT = tuple(i.bit_count() for i in range(512))
_UNITS = ...  # 27 9-tuples (9 rows, 9 cols, 9 boxes) of flat indices 0..80
_PEERS = ...  # 81 20-tuples of peer indices sharing a row, col, or box
```
All index geometry and 9-bit popcounts are precomputed once as tuples so no row/column/box coordinate math runs during solving.

### 2. Initialization & incremental peer propagation

```python
while queue:
    p = q_pop()
    bit = cands[p]
    cands[p] = bit << 9
    rem -= 1
    for q in _peers[p]:
        m = cands[q]
        if m & bit:
            m ^= bit
            if not m:
                return None
            cands[q] = m
            if not (m & (m - 1)):
                q_append(q)
```
- Given clues start with `cands[p] = _c2b[ch]` and are pushed onto `queue`; empty cells start at `511` (`0b111111111`).
- Finalizing `p` sets `cands[p] = bit << 9` and decrements `rem` (unplaced cell count).
- Because `bit < 512`, `m & bit` is nonzero **only** on unsolved peers that still allow `bit`.
- `m ^= bit` removes `bit`; `not m` catches an empty domain (dead branch), and `not (m & (m - 1))` tests whether `m` is now a single set bit (a newly forced naked single).

### 3. Unrolled 27-unit completeness & hidden-single sweep

```python
a, b, c, d, e, f, g, h, i = unit
m0 = cands[a]; m1 = cands[b]
t = m0 & m1;   o = m0 | m1
m2 = cands[c]; t |= o & m2; o |= m2
...
m8 = cands[i]; t |= o & m8; o |= m8

u_rem = o & 511
if u_rem | (o >> 9) != 511:
    return None
hs = u_rem ^ (t & 511)
```
Across the 9 masks `m0 … m8` of a unit:
- **`o` (seen ≥ 1 time):** `u_rem = o & 511` holds digits still available in unsolved cells, while `o >> 9` holds digits already finalized in this unit. If `u_rem | (o >> 9) != 511`, some digit `'1'–'9'` is neither placed nor available anywhere in the unit → immediate contradiction (`None`).
- **`t` (seen ≥ 2 times):** Each step adds `o & m_k` into `t` *before* merging `m_k` into `o`, so bit `d` is set in `t & 511` iff digit `d` is a candidate in **two or more** unsolved cells of the unit.
- **`hs = u_rem ^ (t & 511)` (hidden singles):** Bits in `u_rem` that are **not** in `t` appear in **exactly one** unsolved cell of the unit! The inner loop finds the owner cell `p` (`v = m & hs`):
  - If `v & (v - 1)` is nonzero, two different hidden-single digits both demand cell `p` → contradiction (`None`).
  - Otherwise `cands[p]` is narrowed to `v` and pushed onto `queue`.

### 4. MRV selection & tail-reusing branch loop

```python
for p in _r81:
    m = cands[p]
    if m < 512:
        c = _popcnt[m]
        if c == 2:
            best_p = p
            break
        if c < best_cnt:
            best_cnt = c
            best_p = p
```
Since all 1-candidate cells were already drained by propagation, every unsolved cell has `c ≥ 2` candidates; finding `c == 2` is optimal and exits the scan immediately.

```python
m = cands[best_p]
while True:
    bit = m & -m
    m ^= bit
    if not m:
        cands[best_p] = bit
        q_append(best_p)
        break
    nxt = cands.copy()
    nxt[best_p] = bit
    res = solve(nxt, rem, [best_p])
    if res is not None:
        return res
```
- `bit = m & -m` extracts the lowest candidate bit.
- When `m` still has other bits left, `cands.copy()` snapshots the 81-int board in C for the recursive guess.
- **Last candidate (`not m`):** Instead of allocating one more copy and stack frame, it assigns `cands[best_p] = bit` in place, enqueues `best_p`, and loops back to step 2 in the current frame.

### Worked Example (18-Bit Unit Sweep)

Suppose 6 digits `{1, 2, 3, 4, 5, 6}` are already finalized in a row, and the three remaining unsolved cells allow `{7, 8}`, `{7, 8}`, and `{7, 8, 9}`:
- `(o >> 9) = 0b000111111` (digits `1..6` placed).
- `u_rem = o & 511 = 0b111000000` (digits `7, 8, 9` available) → `u_rem | (o >> 9) == 511` ✓.
- `t & 511 = 0b011000000` (digits `7` and `8` appear in ≥ 2 cells; `9` appears only once).
- `hs = u_rem ^ (t & 511) = 0b100000000` → digit `9` is a **hidden single**, immediately pinning the third cell to `9` without branching!

## Complexity

| Time | Space |
|------|-------|
| `O(9^E)` worst-case theoretical bound; near-constant on 9×9 puzzles | `O(1)` |

`E ≤ 81` is the number of initially empty cells. Naked + hidden single propagation solves easy/medium puzzles with **zero** branches and reduces hard puzzles (like Arto Inkala's) to a handful of MRV guesses, each copying an 81-integer list.

## Edge Cases

- **Already solved board:** all 81 clues propagate in the first `while queue:` pass (`rem == 0`) with zero sweeps or branches.
- **Minimal-clue / hard puzzles (17 clues):** MRV + hidden singles prune contradictions before deep recursion.
- **Two hidden singles colliding on one cell:** caught immediately by `if v & (v - 1): return None`.
