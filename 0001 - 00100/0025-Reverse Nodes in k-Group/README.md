# 25. Reverse Nodes in k-Group

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/)

## Problem

Reverse the nodes of a linked list `k` at a time and return the modified list. If the number of nodes left at the end is less than `k`, they stay in their original order. Only the links may change, not the node values.

**Constraints:** `1 ≤ k ≤ n ≤ 5000`, `0 ≤ Node.val ≤ 1000`. The follow-up asks for `O(1)` extra memory.

## Approach

**Reverse optimistically, and undo only the final partial group.** The usual solution counts `k` nodes ahead before reversing each group, so every node is traversed twice. This solution reverses each group **immediately**, following Python's "easier to ask forgiveness than permission" (EAFP) style:

- If the list ends partway through a group, the next `curr.next` access on `None` raises `AttributeError`.
- The exception handler reverses that partial group **back** to its original order and attaches it.

In the common case each node is touched once. Only the final leftover (at most `k − 1` nodes) is processed twice.

Two special cases come first:
- **`k = 1`:** nothing changes.
- **`k = 2`:** the same pair-swap loop as [24. Swap Nodes in Pairs](../0024-Swap%20Nodes%20in%20Pairs/), which is faster than the general loop.

## Code Walkthrough

### Fast paths

```python
if k == 1:
    return head

if k == 2:
    if not head or not (b := head.next):
        return head
    new_head = b
    while True:
        nxt = b.next
        b.next = head
        if not nxt or not (b := nxt.next):
            head.next = nxt
            return new_head
        head.next = b
        head = nxt
```
`k = 2` uses the look-ahead pair swap: `b → a`, and `a →` the second node of the next pair.

### First group (always complete)

```python
range_k = range(k)
prev_tail = curr = head
prev = None
for _ in range_k:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
new_head = prev
```
- The constraints guarantee `k ≤ n`, so the first group is always complete and can be reversed without any check.
- After the reversal, `prev` (the original `k`-th node) is the new head of the list.
- `prev_tail` (the original head) is now the **tail** of the first group, and the next group gets attached to it.
- `range_k` is created once and reused for every group.

### Remaining groups (optimistic)

```python
try:
    while curr:
        group_tail = curr
        prev = None
        for _ in range_k:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        prev_tail.next = prev
        prev_tail = group_tail
```
- `group_tail` stores the group's first node, which becomes its tail after the reversal.
- The reversal is the standard three-pointer loop. Each group's first node ends up pointing to `None`, so the list stays terminated if this group is the last one.
- After a full group, the previous tail links to the new group head (`prev`), and `prev_tail` moves forward.

### Undo the partial group

```python
except AttributeError:
    curr = prev
    prev = None
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    prev_tail.next = prev
```
- The exception fires when `curr` becomes `None` before `k` nodes have been reversed. At that point `prev` heads the partially reversed leftover chain, whose last node points to `None`.
- Reversing that chain again restores the original order. `prev` then points to the leftover's original first node, which is attached after the last full group.

```python
return new_head
```

### Worked Example

`1 → 2 → 3 → 4 → 5`, `k = 3`

| Phase | Action | List |
|-------|--------|------|
| First group | reverse `1 2 3` | `3 → 2 → 1`, `curr = 4` |
| Loop | reverse `4 5`, then `curr = None` → `None.next` raises `AttributeError` | leftover is `5 → 4` |
| Handler | reverse `5 4` back to `4 → 5`; `1.next = 4` | `3 → 2 → 1 → 4 → 5` ✓ |

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(1)` |

Every node is reversed once, and at most `k − 1` leftover nodes are reversed a second time. Only a constant number of pointers is used, which satisfies the follow-up.

## Edge Cases

- **`k = 1`:** the list is returned unchanged.
- **`k = n`:** the whole list is reversed; the loop never runs.
- **`n` a multiple of `k`:** no exception is raised, and the last group's tail already points to `None`.
- **Leftover nodes:** restored to their original order by the exception handler.
- **`k = 2`:** handled by the dedicated pair-swap fast path.
