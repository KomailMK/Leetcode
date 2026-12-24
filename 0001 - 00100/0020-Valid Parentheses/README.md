# 20. Valid Parentheses

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)

## Problem

Given a string made only of `()[]{}`, decide whether it is **valid**: every opening bracket is closed by the same type of bracket, in the correct order.

**Constraints:** `1 ≤ s.length ≤ 10⁴`; `s` contains only `()[]{}`.

## Approach

**Stack of expected closing brackets, driven by a byte lookup table.** When an opening bracket is read, the stack stores the closing bracket it requires, not the opener itself. Each closing bracket then only needs **one equality check** against the top of the stack.

The solution adds several CPython-level optimizations:

- **Cheap early rejection:** odd length, a closing bracket first, or an opening bracket last.
- **Bytes plus a tuple table:** iterating over `s.encode()` yields small ints, which index directly into a precomputed tuple. There are no dictionary lookups and no character comparisons.
- **Sentinel at the bottom of the stack:** a `0` at the bottom means `pop()` never fails on an empty stack, so the hot loop has no emptiness check.
- **Bound methods:** `push` and `pop` are cached as local variables.

## Code Walkthrough

### Lookup table (built once per class)

```python
_MAP = tuple(
    41 if i == 40 else 93 if i == 91 else 125 if i == 123 else 0
    for i in range(126)
)
```
The table is indexed by ASCII code. Each opener maps to the code of its closer: `(`→`)` (40→41), `[`→`]` (91→93), `{`→`}` (123→125). Every other entry is `0`, which is falsy. With 126 entries, indices up to `}` (125) are valid.

### Early exits

```python
if len(s) & 1:
    return False

b = s.encode()
if not _map[b[0]] or _map[b[-1]]:
    return False
```
- A string of odd length can never be balanced. `& 1` is a fast parity check.
- A valid string must **start with an opener** and **end with a closer**.

### Main loop

```python
stack = [0]
push = stack.append
pop = stack.pop

for c in b:
    close = _map[c]
    if close:
        push(close)
    elif pop() != c:
        return False
```
- **Opener:** push the closing byte it expects.
- **Closer:** pop and compare. A wrong bracket type, or a closer with nothing left to match (which pops the sentinel `0`), fails immediately.

```python
return len(stack) == 1
```
The string is valid only if every opener was matched, leaving just the sentinel.

**Example:** `"([]{})"`

| Byte | Action | Stack (excluding the sentinel) |
|------|--------|-------------------------------|
| `(` | push `)` | `)` |
| `[` | push `]` | `) ]` |
| `]` | pop `]` ✓ | `)` |
| `{` | push `}` | `) }` |
| `}` | pop `}` ✓ | `)` |
| `)` | pop `)` ✓ | – |

The stack is back to `[0]`, so the result is `True`.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

There is one pass over the bytes. The stack holds at most `n / 2` entries (more openers than that fail the end check anyway).

## Edge Cases

- **Odd length** (`"(()"`): rejected immediately.
- **Starts with a closer** (`")("`): rejected before the loop.
- **Wrong nesting** (`"([)]"`): `)` pops the expected `]`, which mismatches, so the result is `False`.
- **Unclosed openers** (`"(("`): rejected up front because the string ends with an opener.
- **More closers than openers mid-string** (`"())("`): the pop returns the sentinel `0`, which mismatches, so the result is `False`.
