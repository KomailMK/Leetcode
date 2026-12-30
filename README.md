# LeetCode Solutions

Optimized solutions to LeetCode problems in **Python 3** and **C++**. Each solution has its own README that covers the problem, the approach, a code walkthrough, the complexity, and edge cases.

![Problems Solved](https://img.shields.io/badge/Solved-45-blue)
![Languages](https://img.shields.io/badge/Languages-Python%20%7C%20C%2B%2B-informational)

## Problems

| # | Problem | Difficulty | Language | Key Technique | Time | Space |
|---|---------|------------|----------|---------------|------|-------|
| 1 | [Two Sum](0001%20-%2000100/0001-two-sum/) | Easy | Python | One-pass hash map | `O(n)` | `O(n)` |
| 2 | [Add Two Numbers](0001%20-%2000100/0002-Add-Two-Numbers/) | Medium | Python | In-place linked-list addition, early carry exit | `O(max(m,n))` | `O(1)` |
| 3 | [Longest Substring Without Repeating Characters](0001%20-%2000100/0003-Longest%20Substring%20Without%20Repeating%20Characters/) | Medium | Python | Sliding window | `O(n·k)` | `O(k)` |
| 4 | [Median of Two Sorted Arrays](0001%20-%2000100/0004-Median%20of%20Two%20Sorted%20Arrays/) | Hard | Python | Binary search on partition | `O(log min(m,n))` | `O(1)` |
| 5 | [Longest Palindromic Substring](0001%20-%2000100/0005-Longest%20Palindromic%20Substring/) | Medium | C++ | Manacher's algorithm | `O(n)` | `O(n)` |
| 6 | [Zigzag Conversion](0001%20-%2000100/0006-Zigzag%20Conversion/) | Medium | Python | Cycle math + `bytearray` slice interleaving | `O(n)` | `O(n)` |
| 7 | [Reverse Integer](0001%20-%2000100/0007-Reverse%20Integer/) | Medium | Python | String reversal, overflow check before conversion | `O(1)` | `O(1)` |
| 8 | [String to Integer (atoi)](0001%20-%2000100/0008-String%20to%20Integer%20%28atoi%29/) | Medium | Python | C-level stripping, 11-digit cap, dict lookup | `O(n)` | `O(n)` |
| 9 | [Palindrome Number](0001%20-%2000100/0009-Palindrome%20Number/) | Easy | Python | String slicing | `O(1)` | `O(1)` |
| 10 | [Regular Expression Matching](0001%20-%2000100/0010-Regular%20Expression%20Matching/) | Hard | C++ | Bit-parallel DP (carry propagation) | `O(\|s\|+\|p\|)` | `O(1)` |
| 11 | [Container With Most Water](0001%20-%2000100/0011-Container%20with%20most%20water/) | Medium | Python | Pruned two pointers | `O(n)` | `O(1)` |
| 12 | [Integer to Roman](0001%20-%2000100/0012-Integer%20to%20Roman/) | Medium | Python | Precomputed lookup tables | `O(1)` | `O(1)` |
| 13 | [Roman to Integer](0001%20-%2000100/0013-Roman%20to%20Integer/) | Easy | Python | Single `lstrip` split + lookup dicts | `O(1)` | `O(1)` |
| 14 | [Longest Common Prefix](0001%20-%2000100/0014-Longest%20Common%20Prefix/) | Easy | Python | Lexicographic min/max comparison | `O(S)` | `O(1)` |
| 15 | [3Sum](0001%20-%2000100/0015-3Sum/) | Medium | Python | Shape partitioning + bitset convolution | `O(n²)` | `O(n)` |
| 16 | [3Sum Closest](0001%20-%2000100/0016-3Sum%20Closest/) | Medium | Python | Bisect trimming + bitset subset-sum DP | `O(n log n + n·V/w)` | `O(V)` |
| 17 | [Letter Combinations of a Phone Number](0001%20-%2000100/0017-Letter%20Combinations%20of%20a%20Phone%20Number/) | Medium | Python | `itertools.product` | `O(4ⁿ·n)` | `O(4ⁿ·n)` |
| 18 | [4Sum](0001%20-%2000100/0018-4Sum/) | Medium | Python | Sweep-line meet-in-the-middle + bisect pruning | `O(n²)` | `O(n²)` |
| 19 | [Remove Nth Node From End of List](0001%20-%2000100/0019-Remove%20Nth%20Node%20From%20End%20of%20List/) | Medium | Python | One-pass two pointers (no dummy node) | `O(L)` | `O(1)` |
| 20 | [Valid Parentheses](0001%20-%2000100/0020-Valid%20Parentheses/) | Easy | Python | ASCII lookup table + sentinel stack | `O(n)` | `O(n)` |
| 21 | [Merge Two Sorted Lists](0001%20-%2000100/0021-Merge%20Two%20Sorted%20Lists/) | Easy | Python | Run-boundary in-place splicing | `O(m+n)` | `O(1)` |
| 22 | [Generate Parentheses](0001%20-%2000100/0022-Generate%20Parentheses/) | Medium | Python | Shared class-level Catalan DP | `O(n·Cₙ)` | `O(n·Cₙ)` |
| 23 | [Merge k Sorted Lists](0001%20-%2000100/0023-Merge%20k%20Sorted%20Lists/) | Hard | Python | Node collection + C-level Timsort (`attrgetter`) | `O(N log N)` | `O(N)` |
| 24 | [Swap Nodes in Pairs](0001%20-%2000100/0024-Swap%20Nodes%20in%20Pairs/) | Medium | Python | Look-ahead iterative pair swapping | `O(n)` | `O(1)` |
| 25 | [Reverse Nodes in k-Group](0001%20-%2000100/0025-Reverse%20Nodes%20in%20k-Group/) | Hard | Python | Optimistic reversal + EAFP partial rollback | `O(n)` | `O(1)` |
| 26 | [Remove Duplicates from Sorted Array](0001%20-%2000100/0026-Remove%20Duplicates%20from%20Sorted%20Array/) | Easy | Python | Hybrid `dict.fromkeys` / `bisect_right` run jumping | `O(k log n)` | `O(1)` |
| 27 | [Remove Element](0001%20-%2000100/0027-Remove%20Element/) | Easy | Python | Domain early exit + in-place slice comprehension | `O(n)` | `O(n)` |
| 28 | [Find the Index of the First Occurrence in a String](0001%20-%2000100/0028-Find%20the%20Index%20of%20the%20First%20Occurrence%20in%20a%20String/) | Easy | Python | Direct `staticmethod(str.find)` C-method binding | `O(n·m)` | `O(1)` |
| 29 | [Divide Two Integers](0001%20-%2000100/0029-Divide%20Two%20Integers/) | Medium | Python | `O(1)` C-level `len(range(...))` progression count | `O(1)` | `O(1)` |
| 30 | [Substring with Concatenation of All Words](0001%20-%2000100/0030-Substring%20with%20Concatenation%20of%20All%20Words/) | Hard | Python | Multi-fast-path + tail-skipping integer-ID sliding window | `O(n·w)` | `O(u·w + n/w)` |
| 31 | [Next Permutation](0001%20-%2000100/0031-Next%20Permutation/) | Medium | Python | Tail-swap fast path + pivot scan & slice reversal | `O(n)` | `O(n)` |
| 32 | [Longest Valid Parentheses](0001%20-%2000100/0032-Longest%20Valid%20Parentheses/) | Hard | Python | Minority-char `split` run compression + register stack | `O(n)` | `O(n)` |
| 33 | [Search in Rotated Sorted Array](0001%20-%2000100/0033-Search%20in%20Rotated%20Sorted%20Array/) | Medium | Python | Pivot binary search + C-level `bisect_left` | `O(log n)` | `O(1)` |
| 34 | [Find First and Last Position of Element in Sorted Array](0001%20-%2000100/0034-Find%20First%20and%20Last%20Position%20of%20Element%20in%20Sorted%20Array/) | Medium | Python | Boundary/singleton shortcuts + `bisect_left`/`bisect_right` | `O(log n)` | `O(1)` |
| 35 | [Search Insert Position](0001%20-%2000100/0035-Search%20Insert%20Position/) | Easy | Python | Local-bound C `bisect_left` | `O(log n)` | `O(1)` |
| 36 | [Valid Sudoku](0001%20-%2000100/0036-Valid%20Sudoku/) | Medium | Python | Unrolled set-cardinality checks + band pruning | `O(1)` | `O(1)` |
| 37 | [Sudoku Solver](0001%20-%2000100/0037-Sudoku%20Solver/) | Hard | Python | 18-bit candidate propagation, hidden singles & MRV | `O(9^E)` | `O(1)` |
| 38 | [Count and Say](0001%20-%2000100/0038-Count%20and%20Say/) | Medium | Python | C-level `replace` + `translate` RLE pipeline | `O(Lₙ)` | `O(Lₙ)` |
| 39 | [Combination Sum](0001%20-%2000100/0039-Combination%20Sum/) | Medium | Python | Suffix-reachability bitset DP + zero-dead-end DFS | `O(n log n + K·n)` | `O(n + T/c₀)` |
| 40 | [Combination Sum II](0001%20-%2000100/0040-Combination%20Sum%20II/) | Medium | Python | Frequency split + bounded-knapsack bitset DFS | `O(n + K·U)` | `O(U + T)` |
| 41 | [First Missing Positive](0001%20-%2000100/0041-First%20Missing%20Positive/) | Hard | Python | Gauss-sum dense shortcut + `filterfalse` set probe | `O(n)` | `O(n)` |
| 42 | [Trapping Rain Water](0001%20-%2000100/0042-Trapping%20Rain%20Water/) | Hard | Python | Global-peak split + budgeted C-chunk `max`/`sum` jumping | `O(n)` | `O(n)` |
| 43 | [Multiply Strings](0001%20-%2000100/0043-Multiply%20Strings/) | Medium | Python | Dict-parsed radix-`10⁸` limb multiplication | `O(m·n)` | `O(m+n)` |
| 44 | [Wildcard Matching](0001%20-%2000100/0044-Wildcard%20Matching/) | Hard | Python | Greedy `*`-segment search + move-to-front anchor & regex guard | `O(\|s\|·\|p\|)` | `O(\|p\|)` |
| 45 | [Jump Game II](0001%20-%2000100/0045-Jump%20Game%20II/) | Medium | Python | BFS layers with global-max backward pruning | `O(n)` | `O(1)` |

**Summary:** 10 Easy · 25 Medium · 10 Hard

## Repository Structure

```
.
├── README.md
└── 0001 - 00100/
    ├── 0001-two-sum/
    │   ├── solution.py
    │   └── README.md
    ├── 0002-Add-Two-Numbers/
    │   ├── solution.py
    │   └── README.md
    └── ...
```

- Problems are grouped into folders of 100 by problem number.
- Each problem folder is named `<number>-<title>` and contains the solution source (`solution.py` or `solution.cpp`) and a `README.md` that explains it.

## How to Use

1. Open a problem folder from the table above.
2. Read its `README.md` for the explanation, then the solution file for the code.
3. To run a solution, paste the `Solution` class into the matching LeetCode editor (**Python3** or **C++**).

## Recurring Optimization Techniques

Several Python solutions use the same CPython performance idioms:

- **Builtins, bound methods, and C descriptors** (`_len=len`, `push = stack.append`, `staticmethod(str.find)`): turn global/attribute lookups into fast locals or eliminate the Python wrapper frame completely.
- **Import-time lookup tables & class-level caches:** move work out of the function call (e.g. Integer ↔ Roman, Valid Parentheses ASCII table, Generate Parentheses shared DP, Sudoku topology & popcounts, Multiply Strings 3-digit limb dict).
- **C-level builtins over Python loops:** `str.lstrip`, `str.find`, `str.replace`/`translate`, `len(range(...))`, slicing, `itertools.product`/`filterfalse`, `dict.fromkeys`, Timsort with `operator.attrgetter`.
- **Integers as bitsets:** perform subset-sum reachability, convolution, and constraint propagation with bitwise shifts, ANDs, and ORs (3Sum, 3Sum Closest, Sudoku Solver, Combination Sum I & II).
- **Range clamping, binary-search pruning & run skipping:** narrow candidate ranges or jump across runs via constraints, `find`/`rfind`, and `bisect` (3Sum, 3Sum Closest, 4Sum, Remove Duplicates, Substring Concatenation).

## Disclaimer

Problem descriptions are summarized in my own words. The full problem statements are © [LeetCode](https://leetcode.com) and available through the links in each README.
