# 44. Wildcard Matching

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [44. Wildcard Matching](https://leetcode.com/problems/wildcard-matching/)

## Problem

Given an input string `s` and a pattern `p`, implement wildcard matching covering the **entire** string `s`:

- `'?'` matches any single character.
- `'*'` matches any sequence of characters (including the empty sequence).

**Constraints:** `0 ≤ s.length, p.length ≤ 2000`; `s` contains only lowercase English letters; `p` contains lowercase English letters, `'?'`, and `'*'`.

## Approach

**Greedy `'*'`-segment decomposition with C-level `find`/`startswith`, move-to-front longest-anchor skipping, and a regex fallback guard.**

Instead of a quadratic `|s| × |p|` DP table, wildcard matching decomposes cleanly around the first and last `'*'` in `p`:

1. **No `'*'` in `p`:** Lengths must match, verified via `s == p` or anchored `'?'`-matching (`_match_at`).
2. **Anchored prefix & suffix:** Everything before the first `'*'` (`p[:first]`) must match the start of `s`, and everything after the last `'*'` (`p[last + 1:]`) must match the end of `s`. This narrows the remaining search window in `s` to `[first, hi)`.
3. **Greedy interior segment search:** The middle pattern `mid = p[first + 1 : last]` splits on `'*'` into `'*'`-free segments `seg₁, seg₂, …`. Because `'*'` can absorb arbitrary characters on either side, matching all segments in order reduces to **greedily finding the earliest match** of each `seg` inside `s[lo:hi]` and advancing `lo` past it:
   - Pure literals (`'?' not in seg`) jump straight in C via `s.find(seg, lo, hi)`.
   - `'?'`-containing segments use `_find_q`: strip outer `'?'`s into index offsets, anchor on the **longest** literal sub-chunk via `s.find`, promote failing chunks to the front (**move-to-front heuristic**), and switch to C's compiled `re` engine if 16 anchor misses occur with `> 32` characters remaining.

## Code Walkthrough

### 1. Anchored `'?'`-segment check (`_match_at`)

```python
def _match_at(s: str, seg: str, start: int, _len=len) -> bool:
    stripped = seg.lstrip("?")
    if not stripped:
        return True
    pos = start + _len(seg) - _len(stripped)
    core = stripped.rstrip("?")
    if "?" not in core:
        return s.startswith(core, pos)
    ...
```
Leading and trailing `'?'`s automatically match any single character (bounds are already verified by the caller), leaving a `core` that starts and ends with literal letters, verified via `s.startswith` on each `'?'`-split literal run.

### 2. Windowed `'?'`-aware search (`_find_q(s, seg, lo, hi)`)

`_find_q` finds the earliest match of `seg` inside `s[lo:hi]` and returns the index **immediately after** the match (or `-1` on failure):
- **All `'?'`s (`"???"`):** succeeds iff `lo + len(seg) ≤ hi`, returning `lo + len(seg)` in `O(1)`.
- **Outer `'?'`s only (`"??abc?"`):** shifts `min_pos = lo + lead` and `max_end = hi − trail`, then calls `s.find(core, min_pos, max_end)` once in C.
- **Two literal chunks (`"ab??cde"`):** searches `s.find` for whichever chunk (`a` or `rest2`) is **longer**, and checks the shorter partner at its fixed relative offset with `s.startswith`.
- **Three or more literal chunks:**
  1. Extracts `(offset, literal, end_pad)` tuples and swaps the **longest** literal to `chunks[0]`.
  2. Uses `s.find(ch0, ...)` to jump to candidate positions and `s.startswith` to verify `chunks[1..k−1]`.
  3. **Fail-first move-to-front:** When `chunks[idx]` mismatches, `s.find(ch, pos + off + 1, ...)` jumps straight to the next occurrence of `chunks[idx]` **and** swaps `chunks[idx]` into `chunks[0]` so rare chunks take over anchoring.
  4. **Linear-time regex fallback (`misses == 16 and max_pos - pos > 32`):** Hands adversarial repetitive cases off to `_re_compile(core.replace("?", ".")).search(s, pos, max_end)` in C.

### 3. Top-level decomposition (`Solution.isMatch`)

```python
first = p.find("*")
if first < 0:
    ...
last = p.rfind("*")
lt = lp - 1 - last
hi = ls - lt
if first > hi:
    return False
```
1. Checks `first > hi` (`len(prefix) + len(suffix) > len(s)`), rejecting too-short strings in `O(1)`.
2. Matches the prefix `p[:first]` against `s[:first]` and the suffix `p[last + 1:]` against `s[hi:]`.
3. If `first == last` (only one `'*'`) or `mid = p[first + 1 : last].strip("*")` is empty, returns `True` immediately!
4. Checks minimum non-`'*'` character count (`len(mid) - mid.count("*") > hi - lo`), then greedily advances `lo` across `mid.split("*")` using `s.find` (for literal segments) or `_find_q` (for segments containing `'?'`).

### Worked Example

`s = "adceb"`, `p = "*a*b"` (`ls = 5`, `lp = 4`)

1. `first = 0` (no fixed prefix), `last = 2`, `lt = 1` (suffix `"b"`), `hi = 5 − 1 = 4`.
2. Suffix check: `lt == 1`, `p[-1] = 'b' == s[-1]` ✓.
3. `mid = p[1:2].strip("*") = "a"` (`'*'` not in `mid`, `'?'` not in `mid`):
   - `s.find("a", first=0, hi=4)` → `0 ≥ 0` → returns **`True`** ✓.

## Complexity

| Time | Space |
|------|-------|
| `O(\|s\| · \|p\|)` worst case; `O(\|s\| + \|p\|)` on typical inputs | `O(\|p\|)` |

Most inputs execute only a handful of C `str.find` / `startswith` calls with zero inner Python character loops.

## Edge Cases

- **Empty `s` and/or empty `p`:** `s = ""`, `p = "***"` → `first = 0, hi = 0`, `mid = ""` → `True`; `s = ""`, `p = "?"` → `len(s) != len(p)` → `False`.
- **Consecutive stars (`"a****b"`):** `strip("*")` and `if seg:` ignore empty segments between stars.
- **Overlapping prefix and suffix** (`s = "aba"`, `p = "ab*ba"`): `first = 2 > hi = 3 − 2 = 1` → `False` immediately!
- **Adversarial periodic inputs** (`s = "a" * 2000`, `p = "*a?a?a?...b*"`): caught by fail-first anchor promotion (which jumps straight to `'b'` and returns `-1` on the first miss!) or the 16-miss C regex guard.
