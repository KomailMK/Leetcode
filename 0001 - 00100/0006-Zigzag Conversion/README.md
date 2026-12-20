# 6. Zigzag Conversion

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [6. Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/)

## Problem

Write string `s` in a zigzag pattern over `numRows` rows (down the rows, then diagonally back up, repeating). Then read the rows from top to bottom and return the resulting string.

```
s = "PAYPALISHIRING", numRows = 4

P     I     N
A   L S   I G
Y A   H R
P     I
→ "PINALSIGYAHRPI"
```

**Constraints:** `1 ≤ s.length ≤ 1000`; `s` contains English letters, `,` and `.`; `1 ≤ numRows ≤ 1000`.

## Approach

**Read the rows directly with arithmetic slices.** The zigzag repeats every `cycle = 2·numRows − 2` characters. Inside each cycle, row `r` gets:

- the **down** character at offset `r`
- the **up** character at offset `cycle − r` (middle rows only)

So each row is just one or two **stepped slices** of the string, and no grid needs to be simulated. The solution converts `s` to `bytes` and builds the output in a pre-sized `bytearray`. Extended slice assignment (`out[a:b:2] = ...`) interleaves the down and up characters at C speed.

## Code Walkthrough

### Fast paths

```python
n = len(s)
if numRows == 1 or numRows >= n:
    return s
if numRows == 2:
    return s[::2] + s[1::2]
if numRows == 3:
    return s[::4] + s[1::2] + s[2::4]
```
- With 1 row, or at least as many rows as characters, the zigzag is the string itself.
- **2 rows** (cycle 2): even indices, then odd indices.
- **3 rows** (cycle 4): row 0 = offsets `0, 4, 8…`, row 1 = **all odd** indices (offsets 1 and 3 in each cycle), row 2 = offsets `2, 6, 10…`.

### General setup

```python
b = s.encode()
out = bytearray(n)
cycle = 2 * numRows - 2
```
The input is ASCII-only, so one byte equals one character. Unlike `str`, a `bytearray` is mutable and accepts stepped slice assignment.

### Case A: the string fits in one partial cycle (`cycle ≥ n`)

```python
if cycle >= n:
    k = cycle - n + 1
    out[:k] = b[:k]
    out[k:n - 1:2] = b[k:numRows - 1]
    out[k + 1:n - 1:2] = b[:numRows - 1:-1]
    out[-1] = b[numRows - 1]
    return out.decode()
```
The characters go down rows `0 … numRows−1` and then partway back up. Row `r`'s up character is at index `cycle − r`, which exists only when `cycle − r < n`.

- Rows `0 … k−1` (with `k = cycle − n + 1`) have **only** their down character → `out[:k] = b[:k]`.
- Rows `k … numRows−2` have two characters: down char `b[r]`, then up char `b[cycle − r]`. As `r` increases, `cycle − r` runs from `n − 1` down to `numRows`, which is the reversed slice `b[:numRows-1:-1]`. The two slices are interleaved into even and odd output positions.
- The bottom row holds the single character `b[numRows − 1]`.

### Case B: one or more full cycles

```python
top = b[::cycle]
pos = len(top)
out[:pos] = top

for r in range(1, numRows - 1):
    down = b[r::cycle]
    up = b[cycle - r::cycle]
    end = pos + len(down) + len(up)
    out[pos:end:2] = down
    out[pos + 1:end:2] = up
    pos = end

out[pos:] = b[numRows - 1::cycle]
return out.decode()
```
- **Top row:** every `cycle`-th character from index 0.
- **Middle row `r`:** in every cycle, the down character comes before the up character, so `len(down)` equals `len(up)` or `len(up) + 1`. Writing `down` to positions `pos, pos+2, …` and `up` to `pos+1, pos+3, …` reproduces the reading order.
- **Bottom row:** every `cycle`-th character from index `numRows − 1`.

### Worked Example

`s = "PAYPALISHIRING"`, `numRows = 4` → `cycle = 6`

| Row | down (`b[r::6]`) | up (`b[6−r::6]`) | Interleaved |
|-----|------------------|------------------|-------------|
| 0 | `P I N` | – | `PIN` |
| 1 | `A S G` | `L I` | `ALSIG` |
| 2 | `Y H` | `A R` | `YAHR` |
| 3 | `P I` | – | `PI` |

Result: `PIN` + `ALSIG` + `YAHR` + `PI` = `"PINALSIGYAHRPI"`.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

Each character is copied a constant number of times, and every copy is a C-level slice operation.

## Edge Cases

- **`numRows = 1`** or **`numRows ≥ len(s)`:** returns `s` unchanged.
- **Short strings that don't complete a cycle:** handled by Case A.
- **Last cycle incomplete:** the stepped slices simply return fewer elements, and the interleaving still holds.
