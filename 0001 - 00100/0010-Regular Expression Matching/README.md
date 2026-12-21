# 10. Regular Expression Matching

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: C++](https://img.shields.io/badge/Language-C%2B%2B-blue)

**LeetCode:** [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/)

## Problem

Implement regular expression matching with support for:

- `.` matches any single character
- `*` matches zero or more of the preceding element

The match must cover the **entire** input string `s`, not just part of it.

**Constraints:** `1 ≤ s.length ≤ 20`, `1 ≤ p.length ≤ 20`; `s` has lowercase letters only; `p` has lowercase letters, `.` and `*`; every `*` has a valid preceding character.

## Approach

**Bit-parallel dynamic programming.** The classic DP table `dp[i][j]` asks whether `s[0..i)` matches `p[0..j)`. Here the whole DP column for one pattern position is stored as a **single 32-bit integer**, which works because `|s| ≤ 20`:

> Bit `i` of `dp` is `1` ⇔ the prefix `s[0..i)` matches the pattern processed so far.

Each pattern token updates **all** string positions at once with a few bitwise operations:

| Token | Meaning | Bit operation |
|-------|---------|---------------|
| `c` or `.` | consume exactly one matching character | `dp = (dp & mask) << 1` |
| `c*` or `.*` | consume any run of matching characters (including none) | `dp \|= ((dp & mask) + mask) ^ mask` |

`mask` has bit `i` set when `s[i]` matches the token's character.

## Code Walkthrough

### Character position masks

```cpp
uint32_t posMask[26] = {};
for (int i = 0; i < m; ++i) {
    posMask[s[i] - 'a'] |= (1u << i);
}
const uint32_t allMask = (1u << m) - 1;
```
`posMask[c]` marks every index where `s` has letter `c`. The wildcard `.` matches every position, which is `allMask`.

### Initial state

```cpp
uint32_t dp = 1u;
```
Only bit 0 is set: the empty prefix of `s` matches the empty pattern.

### Processing pattern tokens

```cpp
for (int j = 0; j < n && dp; ) {
    const uint32_t mask = (p[j] == '.') ? allMask : posMask[p[j] - 'a'];
```
The loop exits early once `dp == 0`, because no state is alive and the match has already failed.

#### Single character: `dp = (dp & mask) << 1`

```cpp
} else {
    dp = (dp & mask) << 1;
    j += 1;
}
```
A state `i` survives only if `s[i]` matches the token, and it then moves to state `i + 1`. All 20 positions are updated with one AND and one shift.

#### Starred character: carry propagation

```cpp
if (j + 1 < n && p[j + 1] == '*') {
    dp |= ((dp & mask) + mask) ^ mask;
    j += 2;
}
```
From an active state `i` where `s[i]` matches, the star can consume `s[i]`, `s[i+1]`, … for as long as the characters keep matching. In other words, it can jump to any position inside the **run of 1-bits** in `mask` that starts at `i`, plus the position just past the run.

Binary addition produces this jump for free:

1. `A = dp & mask` keeps the active states whose next character matches.
2. `A + mask`: a bit of `A` at position `i` adds to the 1 in `mask` at `i`. The carry ripples up through the run of consecutive 1s and stops at the first 0 (the first non-matching character, or bit `m`).
3. `^ mask` keeps only the bits that changed, which are exactly positions `i … end of run`.
4. `dp |= ...` adds these new states and keeps the existing ones (the zero-occurrence case).

Bit `m` is never set in `mask`, so a carry that reaches the end of `s` correctly lands on state `m` (the whole string consumed).

### Result

```cpp
return (dp >> m) & 1u;
```
The match succeeds if state `m` (all of `s` consumed) is active after the whole pattern.

### Worked Example

`s = "aab"`, `p = "c*a*b"` → `m = 3`, `posMask[a] = 0b011`, `posMask[b] = 0b100`, `posMask[c] = 0b000`

| Token | mask | Computation | dp (bits 3..0) |
|-------|------|-------------|----------------|
| start | – | – | `0001` |
| `c*` | `000` | `((0001 & 000) + 000) ^ 000 = 0000` | `0001` |
| `a*` | `011` | `((0001 & 011) + 011) = 0100`; `0100 ^ 0011 = 0111` | `0111` |
| `b` | `100` | `(0111 & 100) << 1 = 1000` | `1000` |

Bit 3 is set, so the result is `true`.

## Complexity

| Time | Space |
|------|-------|
| `O(|s| + |p|)` | `O(1)` |

Building the masks is `O(|s|)`. Each pattern token then costs O(1) word operations. This works because `|s| ≤ 20` fits in one machine word; the general DP takes `O(|s| · |p|)`.

## Edge Cases

- **Pattern that matches the empty string** (`"a*"` vs `""`): the zero-occurrence states are kept by `dp |=`. (LeetCode guarantees `|s| ≥ 1`, but the logic still holds.)
- **`.*`:** `mask = allMask`, so from any active state every later state becomes reachable.
- **Leading `x*` with no matches** (`c*` above): `mask = 0`, so `dp` is unchanged.
- **Early failure:** the loop stops as soon as `dp` becomes `0`.
- **Multiple active states in the same run:** carries merge during the addition, and the `|=` keeps the original states.
