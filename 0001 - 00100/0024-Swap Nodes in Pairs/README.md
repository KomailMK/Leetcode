# 24. Swap Nodes in Pairs

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [24. Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/)

## Problem

Swap every two adjacent nodes of a linked list and return the new head. You may only change the links between nodes, not their values.

**Constraints:** the list has `0–100` nodes, `0 ≤ Node.val ≤ 100`.

## Approach

**Iterative pointer swapping with no dummy node.** For each pair `(a, b)`, `b` should point to `a`, and `a` should point to the **second** node of the next pair, because that node will come first once the next pair is swapped. Looking one pair ahead lets each `a` be linked to its final successor immediately, so no `prev` pointer or dummy head is needed.

The walrus operator (`:=`) checks whether the next pair is complete and assigns its second node in the same expression.

## Code Walkthrough

```python
if not head or not (b := head.next):
    return head
```
With fewer than two nodes there is nothing to swap. Otherwise `b` is the second node.

```python
new_head = b
```
The second node of the first pair becomes the head of the result.

```python
while True:
    nxt = b.next
    b.next = head
```
- `head` is the first node of the current pair (`a`), and `b` is the second.
- `nxt` saves the start of the next pair before any link changes.
- `b.next = head` swaps the current pair.

```python
    if not nxt or not (b := nxt.next):
        head.next = nxt
        return new_head
```
If there is no complete next pair, `a` points to whatever remains: a single leftover node or `None`. The swap is finished.

```python
    head.next = b
    head = nxt
```
Otherwise `b` is now the next pair's second node. `a` links straight to it, since it will come first after its pair is swapped. The loop then moves on to the next pair.

**Example:** `1 → 2 → 3 → 4`

| Step | Pair `(a, b)` | Links set | Result so far |
|------|---------------|-----------|---------------|
| 1 | (1, 2) | `2 → 1`, `1 → 4` | `2 → 1 → 4` |
| 2 | (3, 4) | `4 → 3`, `3 → None` | `2 → 1 → 4 → 3` ✓ |

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(1)` |

There is one pass with a constant number of pointer updates per pair, and no allocation.

## Edge Cases

- **Empty list or a single node:** returned unchanged.
- **Odd length** (`1 → 2 → 3`): the last node stays in place, giving `2 → 1 → 3`.
- **Values are never modified:** only the `.next` links change, as the problem requires.
