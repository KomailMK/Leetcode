# 19. Remove Nth Node From End of List

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

## Problem

Given the `head` of a singly linked list, remove the `n`-th node **from the end** of the list and return its head.

**Constraints:** the list has `1–30` nodes, `0 ≤ Node.val ≤ 100`, `1 ≤ n ≤ size of the list`. The follow-up asks for a single pass.

## Approach

**One pass with two pointers.** Move a `fast` pointer `n` nodes ahead, then advance `fast` and `slow` together. When `fast` reaches the **last** node, `slow` is directly **before** the node to remove, so a single re-link deletes it.

The list length is never computed, and no dummy node is needed. The one case a dummy node would normally handle, removing the head, is checked explicitly.

## Code Walkthrough

```python
fast = head
for _ in range(n):
    fast = fast.next
```
`fast` moves `n` nodes ahead of `head`, which opens a gap of exactly `n` between the two pointers.

```python
if not fast:
    return head.next
```
If `fast` has already run off the end, the list has exactly `n` nodes, so the node to remove is the **head**. Returning `head.next` drops it.

```python
slow = head
while fast.next:
    fast = fast.next
    slow = slow.next
```
Both pointers advance together until `fast` stops on the **last** node. The gap is still `n`, so `slow` is now `n` nodes behind the last node, which is the node just before the target.

```python
slow.next = slow.next.next
return head
```
Skipping over the target unlinks it from the list.

**Example:** `1 → 2 → 3 → 4 → 5`, `n = 2`
- After the head start: `fast = 3`.
- Advance together: `(fast, slow)` = `(4, 2)` → `(5, 3)`. `fast.next` is `None`, so the loop stops.
- `3.next = 5` → `1 → 2 → 3 → 5` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(L)` | `O(1)` |

`L` is the list length. Each node is visited at most once by `fast`.

## Edge Cases

- **Single node, `n = 1`:** `fast` becomes `None`, so `head.next` (`None`) is returned.
- **Removing the head** (`n = L`): handled by the early `if not fast` return.
- **Removing the tail** (`n = 1`): `slow` stops on the second-to-last node, whose `next` becomes `None`.

> **Note:** The `ListNode | None` type hints require Python 3.10+.
