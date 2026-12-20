# 2. Add Two Numbers

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)

## Problem

Two non-negative integers are given as linked lists. Each node holds one digit, and the digits are stored in **reverse order** (least significant digit first). Return their sum as a linked list in the same format.

**Constraints:** each list has `1–100` nodes, `0 ≤ Node.val ≤ 9`, and there are no leading zeros (except the number `0` itself).

## Approach

**In-place digit addition with an early exit.** Because the digits are least-significant first, we can add the lists node by node, like column addition on paper. This solution creates no new result list. Instead it:

1. Writes the sums of the overlapping digits **directly into `l1`**.
2. **Splices** the leftover tail of `l2` onto `l1` if `l2` is longer.
3. Propagates the remaining carry **only as far as needed**, then returns immediately.

At most **one** new node is allocated: the final carry digit.

## Code Walkthrough

```python
head = l1
prev = None
carry = 0
```
`head` is kept for the return value. `prev` follows the last visited node so we can attach a tail or a new node to it.

### 1. Add overlapping digits in place

```python
while l1 and l2:
    s = l1.val + l2.val + carry
    if s >= 10:
        l1.val = s - 10
        carry = 1
    else:
        l1.val = s
        carry = 0
    prev = l1
    l1 = l1.next
    l2 = l2.next
```
The sum of two digits plus a carry is at most `19`, so subtracting `10` replaces the slower `%` / `//` operations.

### 2. Splice the longer tail

```python
if l2:
    prev.next = l2
    l1 = l2
```
If `l2` still has nodes, its remaining digits become the tail of the result. They are linked in rather than copied. After this step `l1` points at whichever tail remains (or `None`).

### 3. Propagate the carry

```python
if carry:
    while l1:
        if l1.val == 9:
            l1.val = 0
            prev = l1
            l1 = l1.next
        else:
            l1.val += 1
            return head
    prev.next = ListNode(1)
```
- A `9` plus a carry becomes `0`, and the carry keeps moving forward.
- Any other digit absorbs the carry, so we **return immediately** without walking the rest of the list.
- If the carry runs past the last node (e.g. `999 + 1`), a new node `1` is appended.

## Complexity

| Time | Space |
|------|-------|
| `O(max(m, n))` | `O(1)` extra |

Each node is visited at most once. Apart from the optional final carry node, no memory is allocated.

## Edge Cases

- **Different lengths:** handled by the splice in step 2.
- **Final carry overflow** (`[9,9] + [1]` → `[0,0,1]`): a new node is appended.
- **Zero** (`[0] + [0]`): returns `[0]`.

> **Note:** The solution modifies the input lists (it reuses `l1`'s nodes and `l2`'s tail). LeetCode allows this, but avoid it where callers still need the original lists.
