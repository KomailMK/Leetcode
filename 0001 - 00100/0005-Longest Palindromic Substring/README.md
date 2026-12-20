# 5. Longest Palindromic Substring

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: C++](https://img.shields.io/badge/Language-C%2B%2B-blue)

**LeetCode:** [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)

## Problem

Given a string `s`, return its longest substring that reads the same forwards and backwards.

**Constraints:** `1 ≤ s.length ≤ 1000`; `s` contains only digits and English letters.

## Approach

**Manacher's algorithm, `O(n)`.** Expanding around every center takes `O(n²)` time. Manacher's algorithm reuses work by mirroring palindrome radii that are already known.

1. **Transform** `s` by placing `#` between characters and sentinels at both ends:
   `"abba"` → `^#a#b#b#a#$`.
   Every palindrome in the new string now has odd length, so even and odd cases need no separate handling. The unique sentinels `^` and `$` stop the expansion without bounds checks.
2. For each position `i`, compute `p[i]`, the palindrome radius centered at `i`. A radius `r` in the transformed string is a palindrome of length `r` in the original.
3. Track the palindrome reaching furthest right (`center`, `right`). For `i` inside it, the mirror position `2·center − i` gives a guaranteed starting radius, so the expansion starts there instead of at zero.

## Code Walkthrough

### Trivial case and transformed buffer

```cpp
const int n = s.size();
if (n <= 1) return s;

char t[2005];
int p[2005];
t[0] = '^';
t[1] = '#';
for (int i = 0; i < n; ++i) {
    t[2 * i + 2] = s[i];
    t[2 * i + 3] = '#';
}
const int m = 2 * n + 3;
t[m - 1] = '$';
```
- The buffers are **fixed-size stack arrays**. The constraint `n ≤ 1000` means the transformed length `2n + 3 ≤ 2003`, so no heap allocation is needed.
- Character `s[k]` lands at index `2k + 2`, and odd indices hold `#`.

### Main loop

```cpp
int center = 0, right = 0;
int bestCenter = 2, bestRadius = 1;

for (int i = 1; i < m - 1; ++i) {
    int r = (i < right) ? min(right - i, p[2 * center - i]) : 0;
    while (t[i + 1 + r] == t[i - 1 - r]) {
        ++r;
    }
    p[i] = r;
```
- **Mirror reuse:** if `i` is inside the rightmost palindrome, its radius is at least that of its mirror, capped at `right - i` so it stays within the known palindrome.
- **Expansion:** extend while the characters on both sides match. The sentinels `^` and `$` never match anything, so the loop always stops inside the buffer.
- `bestCenter = 2, bestRadius = 1` starts the answer at the first character, which is always a valid palindrome.

```cpp
    if (i + r > right) {
        center = i;
        right = i + r;
    }
    if (r > bestRadius) {
        bestRadius = r;
        bestCenter = i;
    }
}
```
This updates the rightmost palindrome and the best answer found so far.

### Mapping back to `s`

```cpp
return s.substr((bestCenter - bestRadius - 1) / 2, bestRadius);
```
The palindrome covers `t[c − r … c + r]`, and both ends are `#`. Its first real character sits at `t[c − r + 1]`, which maps back to `s[(c − r − 1) / 2]`. The length in `s` equals the radius `r`.

### Worked Example

`s = "cbbd"` → `t = ^ # c # b # b # d # $` (indices 0–10)

| i | t[i] | p[i] | note |
|---|------|------|------|
| 2 | c | 1 | `"c"` |
| 4 | b | 1 | `"b"` |
| 5 | # | **2** | `#b#b#` → `"bb"`, new best |
| 6 | b | 1 | mirror of 4 |
| 8 | d | 1 | |

Best: `c = 5, r = 2` → start `(5 − 2 − 1) / 2 = 1`, length `2` → `"bb"`.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

Each successful expansion moves `right` forward, and `right` never exceeds `2n + 3`, so the total expansion work is linear. The two buffers are `O(n)` and live on the stack.

## Edge Cases

- **Length 0 or 1:** returned immediately.
- **Even-length palindromes** (`"abba"`): centered on a `#` in the transformed string.
- **No palindrome longer than 1** (`"abc"`): returns the first character.
- **The whole string is a palindrome:** found at the middle center.
