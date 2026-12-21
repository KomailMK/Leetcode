# 14. Longest Common Prefix

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)

## Problem

Given an array of strings `strs`, return the longest prefix shared by all of them. If there is none, return `""`.

**Constraints:** `1 ≤ strs.length ≤ 200`, `0 ≤ strs[i].length ≤ 200`; strings contain only lowercase English letters.

## Approach

**Compare only the lexicographic minimum and maximum.** In sorted order, every string lies between the smallest (`s1`) and the largest (`s2`). A prefix shared by `s1` and `s2` must therefore be shared by every string in between. So the common prefix of the whole array equals the common prefix of `s1` and `s2`.

`min()` and `max()` find these two strings in linear C-level passes, with no full sort. Afterwards only two strings need to be compared.

## Code Walkthrough

```python
def longestCommonPrefix(
    self, strs: List[str], _min=min, _max=max, _enumerate=enumerate
) -> str:
```
The default arguments bind the builtins as **local variables** for faster lookups.

```python
s1 = _min(strs)
s2 = _max(strs)
```
These are the lexicographically smallest and largest strings.

```python
if s2.startswith(s1):
    return s1
```
**Fast path:** if `s1` is a prefix of `s2`, then `s1` is the answer. This covers identical strings and an empty `s1`, and `startswith` runs in C.

```python
for i, c in _enumerate(s1):
    if c != s2[i]:
        return s1[:i]
return s1
```
Otherwise the two strings are walked in parallel, and the result is everything before the first mismatch. Indexing `s2[i]` is always safe here. If `s2` were shorter than `s1` and matched it all the way, `s2` would be a prefix of `s1` and therefore smaller than `s1`, which contradicts `s1` being the minimum.

**Example:** `["flower", "flow", "flight"]` → `s1 = "flight"`, `s2 = "flower"` → the strings first differ at index 2 (`i` vs `o`), so the result is `"fl"`.

## Complexity

| Time | Space |
|------|-------|
| `O(S)` | `O(1)` |

`S` is the total number of characters across all strings, the worst-case cost of the `min` and `max` comparisons. The final comparison is `O(min(|s1|, |s2|))`.

## Edge Cases

- **Single string:** `s1 == s2`, so it is returned whole.
- **An empty string in the array:** `""` is the minimum, and `startswith("")` is `True`, so the result is `""`.
- **No common prefix** (`["dog", "racecar", "car"]`): the first characters differ, so the result is `""`.
- **All strings identical:** handled by the fast path.
