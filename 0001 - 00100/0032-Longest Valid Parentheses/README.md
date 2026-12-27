# 32. Longest Valid Parentheses

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [32. Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/)

## Problem

Given a string `s` containing only `'('` and `')'`, return the length of the longest valid (well-formed) parentheses **substring**.

**Constraints:** `0 ≤ s.length ≤ 3 · 10⁴`; `s[i]` is `'('` or `')'`.

## Approach

**C-level boundary trimming, structural fast paths, minority-character `split` run compression, and a register-cached run stack.**

Instead of pushing and popping an index per character (`n` Python iterations), this solution compresses `s` into **runs between occurrences of the rarer bracket** using `str.split`, cutting the Python loop to **at most `⌊n / 2⌋` iterations**:

1. **Trim impossible ends:** Leading `')'` and trailing `'('` can never match anything. Stripping them guarantees a non-trivial `s` starts with `'('` and ends with `')'`.
2. **Closed-form fast paths:**
   - No `")("` inside `s` ⇒ `s` has the shape `'('ᵃ + ')'ᵇ`, so the answer is `2 · min(a, b)`.
   - Neither `"(("` nor `"))"` inside `s` ⇒ `s` is `"()()...()"`, so the whole trimmed string of length `n` is valid.
3. **Minority-character tokenization (`str.split`):**
   - Normally we split on `')'`: each piece `p` represents `'(' * k + ')'` (`k = len(p)` openers followed by one closer).
   - If `'('` is strictly rarer than `')'`, reversing `s` and swapping `'(' ↔ ')'` preserves every valid substring length — and splitting that dual string on `')'` produces the **exact same run-length sequence** as `s.split("(")` reversed! Choosing the rarer character guarantees `len(parts) ≤ n // 2`.
4. **Run-level stack machine with top-of-stack in locals:** Processes one integer run length `k` per closer, keeping the active open-group frame `(top_rem, top_len)` in local variables and spilling to lists `st_rem`/`st_len` only when nested unmatched groups accumulate.

## Code Walkthrough

### 1. Boundary trim and C-level fast paths

```python
s = s.lstrip(")").rstrip("(")
n = _len(s)
if n < 2:
    return 0

if ")(" not in s:
    a = s.find(")")
    b = n - a
    return (a if a < b else b) << 1

if "((" not in s and "))" not in s:
    return n
```
- After stripping, `n ≥ 2` guarantees `s[0] == '('` and `s[-1] == ')'`.
- If `")("` never occurs, all `'('`s precede all `')'`s (`a` openers, `b = n − a` closers), giving `2 · min(a, b)`.
- If neither `"(("` nor `"))"` occurs, `s` alternates `"()()...()"` from `'('` to `')'`, so the entire length `n` is balanced.

### 2. Minority-character `split`

```python
if (s.count("(") << 1) < n:
    parts = s.split("(")
    parts.reverse()
    parts.pop()
else:
    parts = s.split(")")
    parts.pop()
```
- **`else` (`')'` count `≤ n / 2`):** Because `s` ends with `')'`, `s.split(")")` ends with a trailing `""`, which `parts.pop()` removes. Each remaining string of length `k` encodes the token `'(' * k + ')'`.
- **`if` (`'('` count `< n / 2`):** Because `s` starts with `'('`, `s.split("(")` begins with a leading `""`. Reversing `parts` moves that `""` to the end where `parts.pop()` drops it, yielding the exact run-length sequence of the reversed, bracket-swapped string in `< n / 2` tokens.

### 3. Run-length stack machine

State variables:
- `cur`: length of the valid substring immediately ending at the current position.
- `top_rem`: number of unmatched `'('`s remaining in the **innermost** open group (0 if none).
- `top_len`: valid substring length that sat **immediately before** those `top_rem` open `'('`s (ready to merge once all `top_rem` openers are closed).
- `st_rem`, `st_len`: parallel stacks storing outer `(top_rem, top_len)` frames.

```python
for k in _map(_len, parts):
    if k == 1:
        cur += 2
```
- **`k == 1` (token `"()"`):** Appends an adjacent `"()"` pair directly onto `cur`.

```python
    elif k:
        if cur > ans:
            ans = cur
        if top_rem:
            push_rem(top_rem)
            push_len(top_len)
        top_rem = k - 1
        top_len = cur
        cur = 2
```
- **`k > 1` (token `'(' * k + ')'`):** `k − 1` unmatched `'('`s sit between the previous `cur` and a new innermost `"()"` (`cur = 2`). We save `ans = max(ans, cur)`, push any active outer frame onto `(st_rem, st_len)`, and record `(top_rem = k − 1, top_len = cur)`.

```python
    elif top_rem > 1:
        cur += 2
        top_rem -= 1
    elif top_rem:
        cur += 2 + top_len
        if st_rem:
            top_rem = pop_rem()
            top_len = pop_len()
        else:
            top_rem = 0
    elif cur:
        if cur > ans:
            ans = cur
        cur = 0
```
- **`k == 0` (token `")"` — a bare closer):**
  - `top_rem > 1`: closes one opener of the current group (`"(" + cur + ")"` → `cur += 2`, `top_rem -= 1`).
  - `top_rem == 1`: closes the **last** opener of the current group, so `"(" + cur + ")"` merges with the valid prefix `top_len` before that group (`cur += 2 + top_len`), and the next outer group is popped into `(top_rem, top_len)`.
  - `top_rem == 0`: unmatched `')'` barrier — commits `cur` into `ans` and resets `cur = 0`.

```python
return ans if ans > cur else cur
```
Returns the best of `ans` and the final active `cur` (in case `top_rem > 0` left an unmerged valid suffix).

### Worked Example

`s = ")()((())())("`

1. **Trim:** `s = "()((())())"` (`n = 10`), fast paths skipped.
2. **Split:** `count("(") = 5` (`10 < 10` is `False`, so `else` branch):
   - `"()((())())".split(")")` → `["(", "(((", "", "(", "", ""]` → `pop()` → lengths `k = [1, 3, 0, 1, 0]`.

| Token (`k`) | Branch | `cur` | `(top_rem, top_len)` | `ans` |
|-------------|--------|-------|----------------------|-------|
| `1` (`"()"`) | `k == 1` | `2` | `(0, 0)` | `0` |
| `3` (`"((()"`) | `k > 1` | `2` | `(2, 2)` | `2` |
| `0` (`")"`) | `top_rem > 1` | `4` | `(1, 2)` | `2` |
| `1` (`"()"`) | `k == 1` | `6` | `(1, 2)` | `2` |
| `0` (`")"`) | `top_rem == 1` (merge `top_len = 2`) | `10` | `(0, 2)` | `2` |

Result: `max(2, 10) = 10` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

All string operations (`lstrip`, `rstrip`, `in`, `count`, `split`) run in linear C loops, and the Python loop executes at most `⌊n / 2⌋` steps with `O(1)` amortized stack operations. `parts` and the stacks use `O(n)` space in the worst case.

## Edge Cases

- **Empty string or only unmatched brackets** (`""`, `")))((("`): trimmed length `< 2`, returns `0`.
- **Single nested block** (`"((()))"` or `"((())"`): resolved in `O(n)` C code by the `")(" not in s` fast path.
- **Alternating pairs** (`"()()()"`): resolved immediately by the no-`"(("`/no-`"))"` fast path.
- **Heavily skewed inputs** (`"(" * 29999 + ")"` or `"(" + ")" * 29999`): fast paths or minority-character `split` reduce the Python loop to 0–1 iterations.
