# 36. Valid Sudoku

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/)

## Problem

Determine whether a partially filled `9 × 9` Sudoku board is valid:

1. Each row contains the digits `'1'–'9'` without repetition.
2. Each column contains the digits `'1'–'9'` without repetition.
3. Each of the nine `3 × 3` sub-boxes contains the digits `'1'–'9'` without repetition.

Only the filled cells need to satisfy these rules; the board does not need to be solvable.

**Constraints:** `board.length == 9`, `board[i].length == 9`, `board[i][j]` is `'1'–'9'` or `'.'`.

## Approach

**C-level set-cardinality checks, loop unrolling, and horizontal-band pruning.**

Instead of iterating cell-by-cell in Python and maintaining 27 sets, each 9-cell unit (row, column, or box) is validated in two C operations (`count(".")` and `{*unit}`):

- Let `k = unit.count(".")` be the number of empty cells in a 9-cell unit (`9 − k` filled digits).
- If `k ≥ 8`, at most **one** digit is present, so a duplicate is impossible — no set is built at all.
- If `k == 0`, `{*unit}` contains only digits, so there are no duplicates iff `len({*unit}) == 9`.
- If `1 ≤ k ≤ 7`, `{*unit}` contains `'.'` plus the distinct digits, so there are no duplicates iff `len({*unit}) == (9 − k) + 1 = 10 − k`.

A fixed tuple `_need = (9, 9, 8, 7, 6, 5, 4, 3)` encodes the required set size for `k = 0 … 7` in one lookup. Moreover, counting how many rows in each 3-row horizontal band are non-empty skips entire bands of `3 × 3` boxes (or the whole board) when duplicates cannot occur across rows.

## Code Walkthrough

### 1. Unrolled row validation

```python
r0, r1, r2, r3, r4, r5, r6, r7, r8 = board

k0 = r0.count(".")
if k0 < 8 and _len({*r0}) != _need[k0]:
    return False
...
```
Unpacking `board` into local variables `r0 … r8` eliminates outer loop and indexing overhead, and keeps `k0 … k8` around to guide box pruning below.

### 2. Sparse-board early exit

```python
n0 = (k0 < 9) + (k1 < 9) + (k2 < 9)
n1 = (k3 < 9) + (k4 < 9) + (k5 < 9)
n2 = (k6 < 9) + (k7 < 9) + (k8 < 9)
if n0 + n1 + n2 < 2:
    return True
```
`n0`, `n1`, and `n2` count how many non-empty rows exist in the top, middle, and bottom 3-row bands. If the entire board has fewer than 2 non-empty rows (`n0 + n1 + n2 < 2`), and that single row already passed validation, no column or `3 × 3` box can contain two digits — returning `True` immediately.

### 3. Column validation via `zip`

```python
for c in _zip(r0, r1, r2, r3, r4, r5, r6, r7, r8):
    k = c.count(".")
    if k < 8 and _len({*c}) != _need[k]:
        return False
```
`zip` transposes the nine row lists into nine 9-element column tuples at C speed, applying the same `count(".")` and `{*c}` test to each column.

### 4. Band-pruned, unrolled `3 × 3` boxes

```python
if n0 > 1:
    a0, a1, a2, a3, a4, a5, a6, a7, a8 = r0
    b0, b1, b2, b3, b4, b5, b6, b7, b8 = r1
    c0, c1, c2, c3, c4, c5, c6, c7, c8 = r2
    g = (a0, a1, a2, b0, b1, b2, c0, c1, c2)
    k = g.count(".")
    if k < 8 and _len({*g}) != _need[k]:
        return False
    ...
```
- **Why `if n0 > 1` is sound:** If a 3-row band has `0` or `1` non-empty rows, every cell in each of its three `3 × 3` boxes comes from at most **one** non-empty row — which was already verified duplicate-free in step 1. The entire band of three boxes is skipped.
- When `n_b > 1`, unpacking the three rows into 27 local variables builds each 9-tuple box directly on the bytecode stack without nested `range(3)` loops.

## Complexity

| Time | Space |
|------|-------|
| `O(1)` | `O(1)` |

The board has a fixed size of `9 × 9 = 81` cells; at most 27 sets of size `≤ 9` are constructed.

## Edge Cases

- **Completely empty board** (all `'.'`): every `k_i == 9`, `n0 + n1 + n2 == 0 < 2`, returns `True` without checking columns or boxes.
- **Completely full valid board** (`k == 0`): `_need[0] == 9` verifies all 9 digits are distinct without `'.'`.
- **Single filled row or single cell:** exits early after the row checks.
- **Duplicate inside a box that doesn't share a row or column:** caught by the unrolled `3 × 3` tuple check for that band.
