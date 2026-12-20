# 1. Two Sum

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Language: Python](https://img.shields.io/badge/Language-Python-blue)

**LeetCode:** [1. Two Sum](https://leetcode.com/problems/two-sum/)

## Problem

You get an integer array `nums` and an integer `target`. Return the indices of the two different elements that add up to `target`. Each input has exactly one solution, and you can return the indices in any order.

**Constraints:** `2 ≤ nums.length ≤ 10⁴`, `-10⁹ ≤ nums[i], target ≤ 10⁹`, exactly one valid answer.

## Approach

**One-pass hash map.** For each number `num`, the partner it needs is `target - num` (its *complement*). If that complement has already appeared, we have the answer. If not, we store the current number so later elements can find it.

The pair is found the moment its second element is reached, so the array is scanned only once.

## Code Walkthrough

```python
seen = {}  # Maps number -> its index
```
A dictionary that maps each value seen so far to its index, with O(1) average lookup.

```python
for i, num in enumerate(nums):
    complement = target - num
    if complement in seen:
        return [seen[complement], i]
    seen[num] = i
```
1. Compute the complement of the current element.
2. If the complement is already in `seen`, return its stored index together with the current index `i`.
3. If not, record `num → i` and keep going.

Checking **before** inserting means an element can never pair with itself. For example, `target = 6` with `nums[i] = 3` only matches a *previous* `3`.

## Complexity

| Time | Space |
|------|-------|
| `O(n)` | `O(n)` |

There is one pass with O(1) average dictionary operations. In the worst case the dictionary holds `n - 1` entries.

## Edge Cases

- **Duplicate values** (`[3, 3]`, target `6`): the first `3` is stored, and the second one finds it.
- **Negative numbers / zero:** the complement arithmetic works for any integers.
- **Answer at the end of the array:** the scan still finds it, at the last element.
