# 30. Substring with Concatenation of All Words

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [30. Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/)

## Problem

Given a string `s` and an array of equal-length strings `words`, return all starting indices in `s` of substrings that are a concatenation of **every** word in `words` (in any permutation) with no extra characters in between.

**Constraints:** `1 ≤ s.length ≤ 10⁴`, `1 ≤ words.length ≤ 5000`, `1 ≤ words[i].length ≤ 30`; `s` and `words[i]` contain lowercase English letters.

## Approach

**Five structural fast paths backed by a bound-narrowed, tail-skipping, integer-ID sliding window.**

Every valid substring has fixed length `total_len = len(words) · w_len`. While the classic solution runs `w_len` word-aligned sliding windows across all of `s`, worst-case inputs (long uniform runs, periodic strings, single-character words, or rare anchor words) can be solved orders of magnitude faster in C. This implementation dispatches through five specialized fast paths before falling back to a heavily pruned general engine:

1. **Exact-length string (`n == total_len`):** one multiset check on `s`.
2. **Uniform single-character words** (e.g. `words = ["aa", "aa"]`): jump across contiguous runs of that character with `str.find`.
3. **Periodic string (`s[k] == s[k + total_len]`):** collapse the whole string to at most `w_len` window checks and emit arithmetic progressions with `range`.
4. **Single distinct multi-character word** (`len(need) == 1`): match `w * num_words` directly or count consecutive copies between `find` and `rfind`.
5. **Single-character words (`w_len == 1`):** narrow `[min_start, max_start]` via `find`/`rfind` and slide a 128-byte ASCII frequency-difference window.
6. **General case:** clamp `[min_start, max_start]` and lock word alignment (`mod w_len`) using unique anchor words, map words to integer IDs `0 … u − 1`, skip ahead by `total_len` whenever a candidate window's **last** word is invalid, and maintain window counts with flat integer arrays and an explicit FIFO queue.

## Code Walkthrough

### C-level counting helper & setup

```python
try:
    from _collections import _count_elements
except ImportError:
    ...
```
`_count_elements(mapping, iterable)` is CPython's internal C accelerator behind `collections.Counter`. Calling it on a plain `dict` counts words at C speed without `Counter` object construction overhead.

```python
n = len(s)
num_words = len(words)
w_len = len(words[0])
total_len = num_words * w_len
if n < total_len:
    return []

need = {}
_count(need, words)
max_start = n - total_len
last_off = total_len - w_len
```
`max_start` is the rightmost possible answer index, and `last_off` is the byte/char offset of the **final word** inside a `total_len` window.

### Fast Path 1: Exact length (`max_start == 0`)

```python
if not max_start:
    got = {}
    if w_len == 1:
        _count(got, s)
    else:
        _count(got, [s[i : i + w_len] for i in range(0, n, w_len)])
    return [0] if got == need else []
```
Only index `0` fits; one frequency comparison decides the answer.

### Fast Path 2: Single distinct uniform-character word (`w == c * w_len`)

```python
if len(need) == 1:
    w = words[0]
    c = w[0]
    if w == c * w_len:
        cnt = s.count(c)
        if cnt < total_len:
            return []
        if cnt == n:
            return list(range(max_start + 1))
        target = w * num_words
        ...
```
Every valid match is simply `total_len` consecutive copies of character `c`:
- If `s` consists purely of `c` (`cnt == n`), **every** start index `0 … max_start` is valid.
- Otherwise `s.find(target)` jumps to the next run of `≥ total_len` copies of `c`, extends `end` to the end of that `c`-run, appends `range(pos, end - total_len + 1)` in one step, and resumes searching at `end + 1`.

### Fast Path 3: Periodic string (`s[k] == s[k + total_len]`)

```python
if (
    s[0] == s[total_len]
    and s[-1] == s[n - 1 - total_len]
    and s.startswith(s[total_len:])
):
```
`s.startswith(s[total_len:])` verifies `s[k] == s[k + total_len]` for all `0 ≤ k < n − total_len` in a single C `memcmp` (guarded by two `O(1)` endpoint checks so non-periodic strings never slice). When `s` has period `total_len`:
- Shifting any window of length `total_len` by `w_len` drops `s[l : l + w_len]` and adds `s[l + total_len : l + total_len + w_len]` — the **exact same word**.
- Every window in the same residue class `i (mod w_len)` therefore has the **identical** word multiset! Testing just the first `min(w_len, max_start + 1)` windows (or 1 window when `w_len == 1`) determines all answers, emitted via `range(i, max_start + 1, w_len)`.

### Fast Path 4: Single distinct multi-character word (`len(need) == 1`)

```python
if len(need) == 1:
    w = words[0]
    target = w * num_words
    first = s.find(target)
    ...
```
With only one distinct word (such as `"ab"`), the only valid substring is `target = w * num_words`:
- `find` checks quickly for zero or one match, or loops `s.find` directly when `num_words == 1`.
- For `num_words > 1` with multiple matches (which can overlap at step `w_len`), `last = s.rfind(target)` bounds the right end, and each alignment `0 … w_len − 1` scans `[first, last + last_off]` counting consecutive copies of `w`.

### Fast Path 5: Single-character words (`w_len == 1`)

```python
if w_len == 1:
    min_start = 0
    for ch, cnt in need.items():
        if s.count(ch) < cnt:
            return []
        lo = s.find(ch)
        if lo - last_off > min_start:
            min_start = lo - last_off
        hi = s.rfind(ch)
        if hi < max_start:
            max_start = hi
```
- **Range clamping:** Every valid window `[l, l + total_len)` must cover at least one occurrence of `ch`, so its right end `l + last_off` must reach `lo` (`l ≥ lo − last_off`) and its left end `l` cannot pass `hi` (`l ≤ hi`).
- **Byte sliding window:** The narrowed slice `s[min_start : max_start + total_len]` is encoded to `bytes`, and a 128-slot `diff` table tracks `need[c] − window[c]` alongside `non_zero` (number of characters with `diff[c] ≠ 0`). Sliding with `zip(b, b[num_words:])` updates counts only when `out_c != in_c` and records `i` whenever `non_zero == 0`.

### General Case: Bound narrowing, alignment lock & integer-ID sliding window

#### 1. Narrow `[min_start, max_start]` and lock `l % w_len`

```python
if u <= 32:
    for w, cnt in need.items():
        lo = s.find(w)
        if lo == -1:
            return []
        hi = s.rfind(w)
        if lo == hi:
            if cnt > 1:
                return []
            rem = lo % w_len
            if fixed_rem == -1:
                fixed_rem = rem
            elif fixed_rem != rem:
                return []
        if lo - last_off > min_start:
            min_start = lo - last_off
        if hi < max_start:
            max_start = hi
```
- Just as in Fast Path 5, `lo` and `hi` clamp `[min_start, max_start]`.
- **Alignment lock:** If a required word `w` occurs **only once** in `s` (`lo == hi`), every valid window must align with `lo` modulo `w_len`. Setting `fixed_rem = lo % w_len` reduces the outer loop from `w_len` residue passes to **one** alignment (and immediately returns `[]` if two unique words sit at incompatible alignments).

#### 2. Integer IDs + Boyer–Moore tail-word skip + FIFO window

```python
while l <= max_start and s[l + last_off : l + total_len] not in wid_map:
    l += total_len
```
- **Tail-word skip:** For a window starting at `l` to succeed, its **last** word slot `[l + last_off, l + total_len)` must be a valid word. If it is not in `wid_map`, *no* aligned window covering that slot can succeed, so `l` jumps past it by a **full `total_len`**.
- **Integer-ID window (`wid_map`, `seen`, `q`, `l_idx`):** Each distinct word gets an integer ID `0 … u − 1`. As `r` advances by `w_len`:
  - **`wid is None` (unknown word):** zeroes out `seen` for active items in `q[l_idx:]`, jumps `l = r + w_len`, applies the tail-word skip again, and restarts.
  - **`seen[wid] > need_cnt[wid]` (excess word):** pops IDs from the front of `q` (advancing `l_idx` and `l`) until the earlier copy of `wid` is evicted.
  - **`r - l == total_len` (full match):** appends `l`, then pops one word (`q[l_idx]`) to slide `l` forward by `w_len`.

### Worked Example (General Case)

`s = "barfoofoobarthefoobarman"`, `words = ["bar", "foo", "the"]` (`w_len = 3`, `num_words = 3`, `total_len = 9`, `last_off = 6`)

1. **Bound narrowing & alignment lock (`u = 3 ≤ 32`):**
   - `"bar"`: `lo = 0`, `hi = 9` → `min_start = 0`, `max_start = 9`.
   - `"foo"`: `lo = 3`, `hi = 15` → unchanged.
   - `"the"`: `lo = 12`, `hi = 12` (`lo == hi`!) → locks `fixed_rem = 12 % 3 = 0`, updates `min_start = max(0, 12 − 6) = 6`, `max_start = min(9, 12) = 9`.
   - Instead of scanning `s[0..24]` across 3 alignments, `starts = (6,)` and `max_r = 9 + 6 = 15`!
2. **Sliding window on alignment `l = 6`:**
   - Tail check at `l = 6`: `s[12:15] = "the" ∈ wid_map` ✓
   - `r = 6 → 9`: `"foo"` (`seen[foo]=1`)
   - `r = 9 → 12`: `"bar"` (`seen[bar]=1`)
   - `r = 12 → 15`: `"the"` (`seen[the]=1`), `r − l = 9 == total_len` → **record `6`**, evict `"foo"`, `l = 9`.
   - `r = 15 → 18`: `"foo"` (`seen[foo]=1`), `r − l = 9 == total_len` → **record `9`**, evict `"bar"`, `l = 12 > max_start = 9` → `break`.
3. **Result:** `[6, 9]` ✓

## Complexity

| Metric | Complexity |
|--------|------------|
| **Time** | `O(n · w_len)` worst case; often `O(n)` via C `find`/`startswith` fast paths, alignment locking, and `total_len` tail skips |
| **Space** | `O(u · w_len + n / w_len)` (excluding output) |

`u ≤ len(words)` is the number of distinct words. Each of the `≤ w_len` alignments advances `r` and `l_idx` monotonically across at most `n / w_len` words, slicing `w_len` characters per step. `wid_map` stores `u` words of length `w_len`, and `q` holds at most `n / w_len` integer IDs across a single contiguous valid run.

## Edge Cases

- **`len(s) < total_len`:** returns `[]` immediately.
- **Duplicate words in `words`** (`["foo", "foo"]`): handled via `need` counts (`need_cnt[wid]`).
- **Missing required word:** caught during `s.find(w) == -1` (when `u ≤ 32`) or by the sliding window never reaching `total_len`.
- **Two unique words at incompatible alignments** (e.g. `"a..b"` where `"aaa"` is at `0 mod 3` and `"bbb"` is at `1 mod 3`): rejected in `O(n)` before the sliding window starts.
- **Adversarial all-`"a"` inputs** (`s = "a" * 10000`, `words = ["a"] * 5000`): resolved in a few microseconds by Fast Path 2.
