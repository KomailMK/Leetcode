# 21. Merge Two Sorted Lists

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)

## Problem

Merge two sorted linked lists into one sorted list by **splicing together** their existing nodes, and return the head of the merged list.

**Constraints:** each list has `0–50` nodes, `-100 ≤ Node.val ≤ 100`, and both lists are sorted in non-decreasing order.

## Approach

**In-place splicing that switches lists only at run boundaries, with no dummy node.** The standard merge creates a dummy head and re-links a node on **every** comparison. This version keeps walking along the *current* list for as long as its next node is still `≤` the head of the *other* list. When the next node is bigger, it **switches lists**: the current node now points to the other list, and the rest of the current list becomes the new "other" list.

- A `.next` pointer is rewritten only at the **boundaries between runs**, not once per node.
- The head value of the other list is cached in `v2`, so each step compares one attribute against a local variable.
- Choosing the smaller head up front makes a dummy node unnecessary.

## Code Walkthrough

```python
if not list1:
    return list2
if not list2:
    return list1
```
If either list is empty, the other one is already the answer.

```python
if list1.val > list2.val:
    list1, list2 = list2, list1

head = list1
v2 = list2.val
```
After the swap, `list1` always starts with the smaller value, so its first node is the merged head. From here on, `list1` is the **current** chain and `list2` is the **other** chain, and `v2` caches the other chain's head value.

```python
while nxt := list1.next:
    if nxt.val > v2:
        list1.next = list2
        list1 = list2
        list2 = nxt
        v2 = nxt.val
    else:
        list1 = nxt
```
- **`nxt.val ≤ v2`:** the next node on the current chain belongs next in the result, so simply advance.
- **`nxt.val > v2`:** the other chain's head must come first. **Switch lists:**
  1. Link the current node to the other chain (`list1.next = list2`).
  2. Continue walking along that chain (`list1 = list2`).
  3. The remainder of the old chain becomes the other chain (`list2 = nxt`), and its head value is cached.
- The strict `>` keeps equal values on the current chain, so fewer switches happen.

```python
list1.next = list2
return head
```
When the current chain runs out, the other chain (already sorted) is attached as the tail.

### Worked Example

`list1 = 1 → 2 → 4`, `list2 = 1 → 3 → 4` (subscripts mark which list a node came from)

| Current node | `nxt` | `v2` | Action |
|--------------|-------|------|--------|
| 1₁ | 2₁ | 1 | 2 > 1 → link `1₁ → 1₂`, switch |
| 1₂ | 3₂ | 2 | 3 > 2 → link `1₂ → 2₁`, switch |
| 2₁ | 4₁ | 3 | 4 > 3 → link `2₁ → 3₂`, switch |
| 3₂ | 4₂ | 4 | 4 ≤ 4 → advance |
| 4₂ | – | 4 | end → link `4₂ → 4₁` |

**Result:** `1 → 1 → 2 → 3 → 4 → 4` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(m + n)` | `O(1)` |

Each node is visited at most once. No nodes are allocated, and the existing ones are only re-linked.

## Edge Cases

- **One or both lists empty:** handled by the early returns.
- **All of one list smaller than the other** (`1→2→3` and `4→5`): no switches at all; the walk reaches the end of `list1` and attaches `list2` once.
- **Equal values across the lists:** the strict `>` keeps the current chain, and the order stays correct.
- **Requires Python 3.8+** for the walrus operator.
