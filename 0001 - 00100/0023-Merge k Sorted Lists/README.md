# 23. Merge k Sorted Lists

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)

## Problem

Given an array of `k` linked lists, each sorted in ascending order, merge them into one sorted linked list and return it.

**Constraints:** `0 ≤ k ≤ 10⁴`, each list has `0–500` nodes, at most `10⁴` nodes in total, `-10⁴ ≤ Node.val ≤ 10⁴`.

## Approach

**Collect every node, sort the nodes in C, and re-link them.** The textbook solutions use a min-heap or divide-and-conquer merging, and both run a Python-level loop for every comparison. This solution:

1. Puts every node (not just its value) into one Python list.
2. Sorts that list with the built-in **Timsort**, using a C-level key function (`operator.attrgetter("val")`).
3. Links the sorted nodes back together in a single pass.

Timsort is **adaptive**: the input is a concatenation of `k` already-sorted runs, which it detects and merges efficiently. All comparisons happen in C, which makes this much faster in CPython than a heap-based merge.

No new nodes are created; the existing ones are only re-linked.

## Code Walkthrough

```python
def mergeKLists(
    self,
    lists: list[ListNode | None],
    _get_val=attrgetter("val"),
    _filter=filter,
) -> ListNode | None:
```
The key function and the `filter` builtin are bound as default arguments, which makes them fast local lookups.

### Trivial cases

```python
non_empty = list(_filter(None, lists))
if not non_empty:
    return None
if len(non_empty) == 1:
    return non_empty[0]
```
- `filter(None, ...)` drops the empty lists (`None`) in C.
- With no lists left, the result is empty. With exactly one list left, it is already sorted.

### Collect all nodes

```python
nodes = []
append = nodes.append
for node in non_empty:
    while node:
        append(node)
        node = node.next
```
Each list is walked once and its nodes are appended in order. The cached `append` method avoids an attribute lookup per node.

### Sort by value

```python
nodes.sort(key=_get_val)
```
`attrgetter("val")` runs in C, so it is cheaper than `lambda n: n.val`. Timsort is **stable**, so equal values keep their original relative order.

### Re-link

```python
it = iter(nodes)
prev = head = next(it)
for node in it:
    prev.next = node
    prev = node
prev.next = None

return head
```
The first node becomes the head, and each node then points to the next one in sorted order. **`prev.next = None` is essential:** the last node may still point into its original list, which could leave a stray tail or create a cycle.

**Example:** `[[1,4,5], [1,3,4], [2,6]]`
- Collected: `1 4 5 1 3 4 2 6`
- Sorted: `1 1 2 3 4 4 5 6`
- Re-linked: `1 → 1 → 2 → 3 → 4 → 4 → 5 → 6` ✓

## Complexity

| Time | Space |
|------|-------|
| `O(N log N)` worst case (close to `O(N log k)` in practice) | `O(N)` |

`N` is the total number of nodes. Timsort's merging of the sorted runs brings the practical cost close to `O(N log k)`. The extra `O(N)` space is the list of node references; a heap would need only `O(k)`, but its per-comparison overhead runs in Python.

## Edge Cases

- **`lists = []` or `[[]]`:** nothing remains after filtering, so the result is `None`.
- **One non-empty list among empty ones:** returned directly.
- **Duplicate values:** the stable sort keeps them in a predictable order.
- **Negative values:** sorting by `val` handles any integers.
