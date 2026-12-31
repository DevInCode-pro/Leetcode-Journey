# LeetCode Journey

[![Quality Checks](https://github.com/DevInCode-pro/Leetcode-Journey/actions/workflows/quality-checks.yml/badge.svg)](https://github.com/DevInCode-pro/Leetcode-Journey/actions/workflows/quality-checks.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![LeetCode Profile](https://img.shields.io/badge/LeetCode-THARUN__DEV__666-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/u/THARUN_DEV_666/)
**contact:d.tharundev@gmail.com**

This is my personal LeetCode log — every problem I've solved so far in **C++** and **Python**, saved as the exact code I submitted and got Accepted with on LeetCode.

- **GitHub:** [DevInCode-pro/Leetcode-Journey](https://github.com/DevInCode-pro/Leetcode-Journey)
- **LeetCode:** [THARUN_DEV_666](https://leetcode.com/u/THARUN_DEV_666/)
- **Achievements:** [LeetCode Guardian Badge & Milestones](./docs/achievements.md)

I keep my original accepted code untouched inside `EASY/`, `MEDIUM/`, and `HARD/` so this repo reflects how I actually solved each problem at the time. Whenever I revisit an older solution and come up with a faster or cleaner approach, I add that separate version under [`optimized-solutions/`](./optimized-solutions) and compare the two in [docs/optimizations.md](./docs/optimizations.md).

---

## Stats at a Glance

<!-- BEGIN:STATS -->
| Metric | Count | Share |
| --- | ---: | ---: |
| **Total Solved Problems** | **210** | **100.0%** |
| Easy | 89 | 42.4% |
| Medium | 90 | 42.9% |
| Hard | 31 | 14.8% |
| C++ Solutions | 110 | 52.4% |
| Python Solutions | 100 | 47.6% |
| Separate Optimized Alternatives | 13 | — |
<!-- END:STATS -->

---

## Difficulty Breakdown

<!-- BEGIN:DIFFICULTY -->
| Difficulty | Problems | C++ | Python | Share | Distribution |
| --- | ---: | ---: | ---: | ---: | --- |
| **EASY** | 89 | 42 | 47 | 42.4% | `████████░░░░░░░░░░░░` |
| **MEDIUM** | 90 | 45 | 45 | 42.9% | `█████████░░░░░░░░░░░` |
| **HARD** | 31 | 23 | 8 | 14.8% | `███░░░░░░░░░░░░░░░░░` |
<!-- END:DIFFICULTY -->

---

## Languages Used

<!-- BEGIN:LANGUAGES -->
| Language | Solutions | Share | Distribution |
| --- | ---: | ---: | --- |
| **Python** | 100 | 47.6% | `██████████░░░░░░░░░░` |
| **C++** | 110 | 52.4% | `██████████░░░░░░░░░░` |
<!-- END:LANGUAGES -->

---

## Progress Log

- **2026-12-15:** Started the repo by importing my first 162 accepted solutions (79 Easy, 66 Medium, 17 Hard).
- **2026-12-16:** Added 2 more Medium solutions (`2044`, `3738`) — 164 total.
- **2026-12-17:** Added 2 more Medium solutions (`1689`, `3872`) — 166 total — and added automated README generation, complexity notes, unit tests, GitHub Actions checks, and separate [`optimized-solutions/`](./optimized-solutions) while keeping all 166 original files byte-for-byte untouched.
- **2026-12-18:** Added 2 Hard solutions (`1028`, `1096`) — 168 total.
- **2026-12-19:** Added 5 C++ solutions: 2 Easy (`1961`, `4144`), 2 Medium (`4145`, `4146`), and 1 Hard (`4147`) — 173 total.
- **2026-12-20:** Added 4 C++ solutions: 1 Easy (`4148`), 2 Medium (`4149`, `4150`), and 1 Hard (`4151`) — 177 total.
- **2026-12-21:** Added 3 Hard C++ solutions (`0732`, `1255`, `2392`) — 180 total.
- **2026-12-22:** Added 2 C++ solutions: 1 Easy (`3545`) and 1 Medium (`3751`) — 182 total.
- **2026-12-23:** Added 2 Medium C++ solutions (`0894`, `3857`) — 184 total.
- **2026-12-24:** Added 4 solutions: 1 Easy (`2469`, C++) and 3 Medium (`0319` C++, `1277` C++, `1641` Python) — 188 total.
- **2026-12-25:** Added 2 Medium solutions: `1038` (Python) and `2265` (C++) — 190 total.
- **2026-12-26:** Added 2 solutions: 1 Easy (`3842`, Python) and 1 Medium (`1282`, C++) — 192 total.
- **2026-12-27:** Added 6 solutions: 2 Easy (`3894` Python, `4153` C++), 2 Medium (`4154` C++, `4155` C++), and 2 Hard (`2088` C++, `4156` C++) — 198 total.
- **2026-12-28:** Added 2 Medium C++ solutions (`0877`, `1043`) — **200 total milestone!**
- **2026-12-29:** Added 3 Hard solutions: `1411` (C++), `1611` (Python), and `3530` (C++) — 203 total.
- **2026-12-30:** Added 3 solutions: 1 Easy (`2053`, Python) and 2 Medium (`0005` C++, `0053` C++) — 206 total.
- **2026-12-31:** Added 4 solutions: 1 Easy (`1791`, Python), 1 Medium (`1140`, C++), and 2 Hard (`1402` C++, `1931` C++) — 210 total.

---

## What's Inside

```text
Leetcode-Journey/
├── EASY/                         # My exact accepted Easy submissions (untouched)
├── MEDIUM/                       # My exact accepted Medium submissions (untouched)
├── HARD/                         # My exact accepted Hard submissions (untouched)
├── optimized-solutions/          # Separate improved versions when I revisited a problem
├── metadata/
│   └── solutions.json            # Problem IDs, topics, algorithms, and complexities
├── docs/
│   ├── achievements.md           # LeetCode badges & contest milestones (Guardian badge)
│   ├── assets/                   # Badge images and static assets
│   ├── optimizations.md          # Notes comparing original vs. optimized approaches
│   └── modifications.md          # Preservation record & code-review notes
├── scripts/
│   ├── generate_readme.py        # Rebuilds stats, topic counts, and tables in README.md
│   └── validate_repository.py    # Checks file naming, metadata, syntax, and C++ builds
├── tests/
│   ├── cpp_preamble.hpp          # LeetCode types/headers for local & CI C++ checks
│   └── test_repository.py        # Tests for originals, optimized solutions, and scripts
├── .github/
│   ├── workflows/quality-checks.yml
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

---

## Topics Covered

<!-- BEGIN:TOPICS -->
Topics across my 210 solved problems (69 tags from LeetCode):

| Topic | Count | Sample Solutions |
| --- | ---: | --- |
| Array | 127 | [0001](./EASY/0001-two-sum.cpp), [0014](./EASY/0014-longest-common-prefix.py), [0027](./EASY/0027-remove-element.cpp), [0035](./EASY/0035-search-insert-position.cpp), +123 more |
| Math | 55 | [0009](./EASY/0009-palindrome-number.py), [0013](./EASY/0013-roman-to-integer.py), [0292](./EASY/0292-nim-game.py), [0412](./EASY/0412-fizz-buzz.py), +51 more |
| String | 53 | [0013](./EASY/0013-roman-to-integer.py), [0014](./EASY/0014-longest-common-prefix.py), [0344](./EASY/0344-reverse-string.cpp), [0412](./EASY/0412-fizz-buzz.py), +49 more |
| Dynamic Programming | 35 | [0118](./EASY/0118-pascals-triangle.py), [0005](./MEDIUM/0005-longest-palindromic-substring.cpp), [0022](./MEDIUM/0022-generate-parentheses.py), [0053](./MEDIUM/0053-maximum-subarray.cpp), +31 more |
| Hash Table | 30 | [0001](./EASY/0001-two-sum.cpp), [0013](./EASY/0013-roman-to-integer.py), [0349](./EASY/0349-intersection-of-two-arrays.py), [0771](./EASY/0771-jewels-and-stones.cpp), +26 more |
| Simulation | 29 | [0412](./EASY/0412-fizz-buzz.py), [1920](./EASY/1920-build-array-from-permutation.cpp), [1929](./EASY/1929-concatenation-of-array.cpp), [2011](./EASY/2011-final-value-of-variable-after-performing-operations.py), +25 more |
| Sorting | 29 | [0349](./EASY/0349-intersection-of-two-arrays.py), [0414](./EASY/0414-third-maximum-number.cpp), [0888](./EASY/0888-fair-candy-swap.py), [0977](./EASY/0977-squares-of-a-sorted-array.cpp), +25 more |
| Two Pointers | 23 | [0027](./EASY/0027-remove-element.cpp), [0283](./EASY/0283-move-zeroes.cpp), [0344](./EASY/0344-reverse-string.cpp), [0349](./EASY/0349-intersection-of-two-arrays.py), +19 more |
| Greedy | 21 | [3545](./EASY/3545-minimum-deletions-for-at-most-k-distinct-characters.cpp), [4070](./EASY/4070-minimum-rotations-to-dial-a-number-i.cpp), [4083](./EASY/4083-minimum-deletions-to-make-array-sharp.cpp), [4116](./EASY/4116-assign-umbrella-on-rainy-days.cpp), +17 more |
| Bit Manipulation | 17 | [1486](./EASY/1486-xor-operation-in-an-array.py), [2220](./EASY/2220-minimum-bit-flips-to-convert-number.cpp), [4092](./EASY/4092-binary-digit-score.py), [4111](./EASY/4111-count-consistent-subarrays-i.py), +13 more |
| Binary Search | 13 | [0035](./EASY/0035-search-insert-position.cpp), [0349](./EASY/0349-intersection-of-two-arrays.py), [0888](./EASY/0888-fair-candy-swap.py), [1351](./EASY/1351-count-negative-numbers-in-a-sorted-matrix.py), +9 more |
| Backtracking | 11 | [0022](./MEDIUM/0022-generate-parentheses.py), [0039](./MEDIUM/0039-combination-sum.py), [0040](./MEDIUM/0040-combination-sum-ii.py), [0046](./MEDIUM/0046-permutations.py), +7 more |
| Enumeration | 11 | [2778](./EASY/2778-sum-of-squares-of-special-elements.py), [3411](./EASY/3411-maximum-subarray-with-equal-products.py), [4074](./EASY/4074-maximum-product-pair-with-target-sum.cpp), [4111](./EASY/4111-count-consistent-subarrays-i.py), +7 more |
| Matrix | 11 | [1351](./EASY/1351-count-negative-numbers-in-a-sorted-matrix.py), [1672](./EASY/1672-richest-customer-wealth.py), [3898](./EASY/3898-find-the-degree-of-each-vertex.py), [0885](./MEDIUM/0885-spiral-matrix-iii.cpp), +7 more |
| Number Theory | 10 | [3411](./EASY/3411-maximum-subarray-with-equal-products.py), [1201](./MEDIUM/1201-ugly-number-iii.py), [1492](./MEDIUM/1492-the-kth-factor-of-n.py), [2221](./MEDIUM/2221-find-triangular-sum-of-an-array.py), +6 more |
| Counting | 8 | [1512](./EASY/1512-number-of-good-pairs.cpp), [2053](./EASY/2053-kth-distinct-string-in-an-array.py), [3545](./EASY/3545-minimum-deletions-for-at-most-k-distinct-characters.cpp), [4148](./EASY/4148-total-character-score.cpp), +4 more |
| Prefix Sum | 8 | [1480](./EASY/1480-running-sum-of-1d-array.cpp), [3364](./EASY/3364-minimum-positive-sum-subarray.py), [1140](./MEDIUM/1140-stone-game-ii.cpp), [1769](./MEDIUM/1769-minimum-number-of-operations-to-move-all-balls-to-each-box.py), +4 more |
| Stack | 8 | [1021](./EASY/1021-remove-outermost-parentheses.cpp), [2000](./EASY/2000-reverse-prefix-of-word.py), [0921](./MEDIUM/0921-minimum-add-to-make-parentheses-valid.cpp), [1190](./MEDIUM/1190-reverse-substrings-between-each-pair-of-parentheses.py), +4 more |
| Graph Theory | 7 | [1791](./EASY/1791-find-center-of-star-graph.py), [3898](./EASY/3898-find-the-degree-of-each-vertex.py), [4122](./MEDIUM/4122-earliest-signal-activation-times.cpp), [2076](./HARD/2076-process-restricted-friend-requests.cpp), +3 more |
| Combinatorics | 6 | [0062](./MEDIUM/0062-unique-paths.cpp), [1201](./MEDIUM/1201-ugly-number-iii.py), [1641](./MEDIUM/1641-count-sorted-vowel-strings.py), [2221](./MEDIUM/2221-find-triangular-sum-of-an-array.py), +2 more |
| Sliding Window | 6 | [3364](./EASY/3364-minimum-positive-sum-subarray.py), [3411](./EASY/3411-maximum-subarray-with-equal-products.py), [0438](./MEDIUM/0438-find-all-anagrams-in-a-string.cpp), [0567](./MEDIUM/0567-permutation-in-string.py), +2 more |
| Depth-First Search | 5 | [1038](./MEDIUM/1038-binary-search-tree-to-greater-sum-tree.py), [1202](./MEDIUM/1202-smallest-string-with-swaps.py), [1992](./MEDIUM/1992-find-all-groups-of-farmland.py), [2265](./MEDIUM/2265-count-nodes-equal-to-average-of-subtree.cpp), +1 more |
| Game Theory | 5 | [0292](./EASY/0292-nim-game.py), [0877](./MEDIUM/0877-stone-game.cpp), [1140](./MEDIUM/1140-stone-game-ii.cpp), [1561](./MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp), +1 more |
| Heap (Priority Queue) | 5 | [2974](./EASY/2974-minimum-number-game.py), [3947](./MEDIUM/3947-maximum-number-of-items-from-sale-ii.py), [4122](./MEDIUM/4122-earliest-signal-activation-times.cpp), [3266](./HARD/3266-final-array-state-after-k-multiplication-operations-ii.cpp), +1 more |
| Binary Tree | 4 | [0894](./MEDIUM/0894-all-possible-full-binary-trees.cpp), [1038](./MEDIUM/1038-binary-search-tree-to-greater-sum-tree.py), [2265](./MEDIUM/2265-count-nodes-equal-to-average-of-subtree.cpp), [1028](./HARD/1028-recover-a-tree-from-preorder-traversal.cpp) |
| Bracket Sequences | 4 | [1021](./EASY/1021-remove-outermost-parentheses.cpp), [0022](./MEDIUM/0022-generate-parentheses.py), [0921](./MEDIUM/0921-minimum-add-to-make-parentheses-valid.cpp), [1190](./MEDIUM/1190-reverse-substrings-between-each-pair-of-parentheses.py) |
| Breadth-First Search | 4 | [1202](./MEDIUM/1202-smallest-string-with-swaps.py), [1992](./MEDIUM/1992-find-all-groups-of-farmland.py), [4135](./MEDIUM/4135-minimum-steps-to-target-cell.py), [1096](./HARD/1096-brace-expansion-ii.cpp) |
| Tree | 4 | [0894](./MEDIUM/0894-all-possible-full-binary-trees.cpp), [1038](./MEDIUM/1038-binary-search-tree-to-greater-sum-tree.py), [2265](./MEDIUM/2265-count-nodes-equal-to-average-of-subtree.cpp), [1028](./HARD/1028-recover-a-tree-from-preorder-traversal.cpp) |
| Brainteaser | 3 | [0292](./EASY/0292-nim-game.py), [0319](./MEDIUM/0319-bulb-switcher.cpp), [2396](./MEDIUM/2396-strictly-palindromic-number.cpp) |
| Divide and Conquer | 3 | [0053](./MEDIUM/0053-maximum-subarray.cpp), [0761](./HARD/0761-special-binary-string.py), [4147](./HARD/4147-sum-of-subarray-extremum-ratios-ii.cpp) |
| Minimax | 3 | [0292](./EASY/0292-nim-game.py), [0877](./MEDIUM/0877-stone-game.cpp), [1140](./MEDIUM/1140-stone-game-ii.cpp) |
| Monotonic Stack | 3 | [1526](./HARD/1526-minimum-number-of-increments-on-subarrays-to-form-a-target-array.cpp), [4114](./HARD/4114-count-consistent-subarrays-ii.py), [4151](./HARD/4151-sum-of-subarray-extremum-ratios-iv.cpp) |
| Union-Find | 3 | [1202](./MEDIUM/1202-smallest-string-with-swaps.py), [4136](./MEDIUM/4136-minimum-operations-to-make-array-palindromic.py), [2076](./HARD/2076-process-restricted-friend-requests.cpp) |
| Bitmask | 2 | [1255](./HARD/1255-maximum-score-words-formed-by-letters.cpp), [3530](./HARD/3530-maximum-profit-from-valid-topological-order-in-dag.cpp) |
| Bubble Sort | 2 | [1051](./EASY/1051-height-checker.cpp), [0075](./MEDIUM/0075-sort-colors.cpp) |
| Graph Coloring | 2 | [1411](./HARD/1411-number-of-ways-to-paint-n-3-grid.cpp), [1931](./HARD/1931-painting-a-grid-with-three-different-colors.cpp) |
| Memoization | 2 | [0894](./MEDIUM/0894-all-possible-full-binary-trees.cpp), [1611](./HARD/1611-minimum-one-bit-operations-to-make-integers-zero.py) |
| Recursion | 2 | [0894](./MEDIUM/0894-all-possible-full-binary-trees.cpp), [1611](./HARD/1611-minimum-one-bit-operations-to-make-integers-zero.py) |
| Segment Tree | 2 | [0732](./HARD/0732-my-calendar-iii.cpp), [4156](./HARD/4156-number-of-subarrays-with-bitwise-and-equal-to-gcd-ii.cpp) |
| Shortest Path | 2 | [4122](./MEDIUM/4122-earliest-signal-activation-times.cpp), [4137](./HARD/4137-sort-array-using-prefix-reversals-ii.py) |
| String Matching | 2 | [4105](./HARD/4105-repeated-string-match-ii.py), [4109](./HARD/4109-count-valid-suffix-sorts-ii.py) |
| Topological Sort | 2 | [2392](./HARD/2392-build-a-matrix-with-conditions.cpp), [3530](./HARD/3530-maximum-profit-from-valid-topological-order-in-dag.cpp) |
| Zero-Sum Game | 2 | [0877](./MEDIUM/0877-stone-game.cpp), [1140](./MEDIUM/1140-stone-game-ii.cpp) |
| Algorithm X | 1 | [0037](./HARD/0037-sudoku-solver.cpp) |
| Binary Indexed Tree | 1 | [4128](./HARD/4128-weighted-range-sum-queries.py) |
| Binary Search Tree | 1 | [1038](./MEDIUM/1038-binary-search-tree-to-greater-sum-tree.py) |
| Counting Sort | 1 | [1051](./EASY/1051-height-checker.cpp) |
| Dancing Links | 1 | [0037](./HARD/0037-sudoku-solver.cpp) |
| Design | 1 | [0732](./HARD/0732-my-calendar-iii.cpp) |
| Directed Acyclic Graph | 1 | [2392](./HARD/2392-build-a-matrix-with-conditions.cpp) |
| Euclidean Algorithm | 1 | [1201](./MEDIUM/1201-ugly-number-iii.py) |
| Geometry | 1 | [1828](./MEDIUM/1828-queries-on-number-of-points-inside-a-circle.cpp) |
| Greatest Common Divisor | 1 | [1201](./MEDIUM/1201-ugly-number-iii.py) |
| Hash Function | 1 | [4109](./HARD/4109-count-valid-suffix-sorts-ii.py) |
| Impartial Game | 1 | [0292](./EASY/0292-nim-game.py) |
| Inclusion-Exclusion Principle | 1 | [1201](./MEDIUM/1201-ugly-number-iii.py) |
| Least Common Multiple | 1 | [1201](./MEDIUM/1201-ugly-number-iii.py) |
| Linked List | 1 | [0083](./EASY/0083-remove-duplicates-from-sorted-list.cpp) |
| Manacher | 1 | [0005](./MEDIUM/0005-longest-palindromic-substring.cpp) |
| Nim Game | 1 | [0292](./EASY/0292-nim-game.py) |
| Ordered Set | 1 | [0732](./HARD/0732-my-calendar-iii.cpp) |
| Primality Test | 1 | [2523](./MEDIUM/2523-closest-prime-numbers-in-range.py) |
| Prime Factorization | 1 | [1492](./MEDIUM/1492-the-kth-factor-of-n.py) |
| Prime Number Sieve | 1 | [2523](./MEDIUM/2523-closest-prime-numbers-in-range.py) |
| Queue | 1 | [0950](./MEDIUM/0950-reveal-cards-in-increasing-order.py) |
| Quicksort | 1 | [0075](./MEDIUM/0075-sort-colors.cpp) |
| Rolling Hash | 1 | [4109](./HARD/4109-count-valid-suffix-sorts-ii.py) |
| Sieve Theory | 1 | [2523](./MEDIUM/2523-closest-prime-numbers-in-range.py) |
| Trie | 1 | [0014](./EASY/0014-longest-common-prefix.py) |
<!-- END:TOPICS -->

---

## All Solutions

Every row below is generated from [`metadata/solutions.json`](./metadata/solutions.json) and matches the actual algorithm and Big-O complexity of my submitted file. Problems marked with `(opt)` also have a separate improved version in [`optimized-solutions/`](./optimized-solutions).

<!-- BEGIN:INDEX -->
### EASY (89)

<details>
<summary>Show all 89 Easy solutions</summary>

| ID | Problem | Language | Algorithm / Topic | Solution | Time | Space |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | Two Sum | C++ | Brute Force Pairwise Search | [`0001-two-sum.cpp`](./EASY/0001-two-sum.cpp) ([opt](./optimized-solutions/EASY/0001-two-sum.cpp)) | `O(n^2)` | `O(1)` |
| 9 | Palindrome Number | Python | Digit Reversal | [`0009-palindrome-number.py`](./EASY/0009-palindrome-number.py) | `O(log10(x))` | `O(1)` |
| 13 | Roman to Integer | Python | Adjacent Pair Scan | [`0013-roman-to-integer.py`](./EASY/0013-roman-to-integer.py) | `O(n)` | `O(1)` |
| 14 | Longest Common Prefix | Python | Horizontal Scanning | [`0014-longest-common-prefix.py`](./EASY/0014-longest-common-prefix.py) | `O(S)` | `O(1)` |
| 27 | Remove Element | C++ | Two Pointers | [`0027-remove-element.cpp`](./EASY/0027-remove-element.cpp) | `O(n)` | `O(1)` |
| 35 | Search Insert Position | C++ | Linear Scan | [`0035-search-insert-position.cpp`](./EASY/0035-search-insert-position.cpp) ([opt](./optimized-solutions/EASY/0035-search-insert-position.cpp)) | `O(n)` | `O(1)` |
| 83 | Remove Duplicates from Sorted List | C++ | Linked List Traversal | [`0083-remove-duplicates-from-sorted-list.cpp`](./EASY/0083-remove-duplicates-from-sorted-list.cpp) | `O(n)` | `O(1)` |
| 118 | Pascal's Triangle | Python | Recursive Row Construction | [`0118-pascals-triangle.py`](./EASY/0118-pascals-triangle.py) | `O(numRows^2)` | `O(numRows^2)` |
| 283 | Move Zeroes | C++ | Two Pointers | [`0283-move-zeroes.cpp`](./EASY/0283-move-zeroes.cpp) | `O(n)` | `O(1)` |
| 292 | Nim Game | Python | Game Theory / Modulo Bitmask | [`0292-nim-game.py`](./EASY/0292-nim-game.py) | `O(1)` | `O(1)` |
| 344 | Reverse String | C++ | In-Place Reverse | [`0344-reverse-string.cpp`](./EASY/0344-reverse-string.cpp) | `O(n)` | `O(1)` |
| 349 | Intersection of Two Arrays | Python | Hash Set Intersection | [`0349-intersection-of-two-arrays.py`](./EASY/0349-intersection-of-two-arrays.py) | `O(n + m)` | `O(n + m)` |
| 412 | Fizz Buzz | Python | Simulation / Modulo Rules | [`0412-fizz-buzz.py`](./EASY/0412-fizz-buzz.py) | `O(n)` | `O(n)` |
| 414 | Third Maximum Number | C++ | Three-Pass Maximum Scan | [`0414-third-maximum-number.cpp`](./EASY/0414-third-maximum-number.cpp) | `O(n)` | `O(1)` |
| 709 | To Lower Case | C++ | ASCII Character Mapping | [`0709-to-lower-case.cpp`](./EASY/0709-to-lower-case.cpp) | `O(n)` | `O(1)` |
| 771 | Jewels and Stones | C++ | Linear Character Counting | [`0771-jewels-and-stones.cpp`](./EASY/0771-jewels-and-stones.cpp) ([opt](./optimized-solutions/EASY/0771-jewels-and-stones.cpp)) | `O(\|J\| * \|S\|)` | `O(1)` |
| 888 | Fair Candy Swap | Python | Hash Set Lookup | [`0888-fair-candy-swap.py`](./EASY/0888-fair-candy-swap.py) | `O(n + m)` | `O(n + m)` |
| 977 | Squares of a Sorted Array | C++ | Transform and Sort | [`0977-squares-of-a-sorted-array.cpp`](./EASY/0977-squares-of-a-sorted-array.cpp) ([opt](./optimized-solutions/EASY/0977-squares-of-a-sorted-array.cpp)) | `O(n log n)` | `O(log n)` |
| 1021 | Remove Outermost Parentheses | C++ | Parenthesis Depth Counter | [`1021-remove-outermost-parentheses.cpp`](./EASY/1021-remove-outermost-parentheses.cpp) | `O(n)` | `O(n)` |
| 1051 | Height Checker | C++ | Sorting Comparison | [`1051-height-checker.cpp`](./EASY/1051-height-checker.cpp) | `O(n log n)` | `O(n)` |
| 1207 | Unique Number of Occurrences | C++ | Sorting and Run Counting | [`1207-unique-number-of-occurrences.cpp`](./EASY/1207-unique-number-of-occurrences.cpp) ([opt](./optimized-solutions/EASY/1207-unique-number-of-occurrences.cpp)) | `O(n log n)` | `O(n)` |
| 1295 | Find Numbers with Even Number of Digits | C++ | String Digit Counting | [`1295-find-numbers-with-even-number-of-digits.cpp`](./EASY/1295-find-numbers-with-even-number-of-digits.cpp) | `O(n log10(M))` | `O(log10(M))` |
| 1351 | Count Negative Numbers in a Sorted Matrix | Python | String Serialization Sign Count | [`1351-count-negative-numbers-in-a-sorted-matrix.py`](./EASY/1351-count-negative-numbers-in-a-sorted-matrix.py) | `O(m * n * D)` | `O(m * n * D)` |
| 1385 | Find the Distance Value Between Two Arrays | Python | Brute Force Nested Check | [`1385-find-the-distance-value-between-two-arrays.py`](./EASY/1385-find-the-distance-value-between-two-arrays.py) ([opt](./optimized-solutions/EASY/1385-find-the-distance-value-between-two-arrays.py)) | `O(n * m)` | `O(1)` |
| 1431 | Kids With the Greatest Number of Candies | C++ | Maximum Scan | [`1431-kids-with-the-greatest-number-of-candies.cpp`](./EASY/1431-kids-with-the-greatest-number-of-candies.cpp) | `O(n)` | `O(n)` |
| 1480 | Running Sum of 1d Array | C++ | In-Place Prefix Sum | [`1480-running-sum-of-1d-array.cpp`](./EASY/1480-running-sum-of-1d-array.cpp) | `O(n)` | `O(1)` |
| 1486 | XOR Operation in an Array | Python | Array Construction + XOR Fold | [`1486-xor-operation-in-an-array.py`](./EASY/1486-xor-operation-in-an-array.py) | `O(n)` | `O(n)` |
| 1512 | Number of Good Pairs | C++ | Brute Force Pair Enumeration | [`1512-number-of-good-pairs.cpp`](./EASY/1512-number-of-good-pairs.cpp) ([opt](./optimized-solutions/EASY/1512-number-of-good-pairs.cpp)) | `O(n^2)` | `O(1)` |
| 1672 | Richest Customer Wealth | Python | Row Sum Maximum | [`1672-richest-customer-wealth.py`](./EASY/1672-richest-customer-wealth.py) | `O(m * n)` | `O(1)` |
| 1791 | Find Center of Star Graph | Python | Shared Vertex Check Across Two Edges | [`1791-find-center-of-star-graph.py`](./EASY/1791-find-center-of-star-graph.py) | `O(1)` | `O(1)` |
| 1816 | Truncate Sentence | Python | String Split and Join | [`1816-truncate-sentence.py`](./EASY/1816-truncate-sentence.py) | `O(n)` | `O(n)` |
| 1844 | Replace All Digits with Characters | Python | In-Place Bytearray Mutation | [`1844-replace-all-digits-with-characters.py`](./EASY/1844-replace-all-digits-with-characters.py) | `O(n)` | `O(n)` |
| 1920 | Build Array from Permutation | C++ | Direct Index Mapping | [`1920-build-array-from-permutation.cpp`](./EASY/1920-build-array-from-permutation.cpp) | `O(n)` | `O(n)` |
| 1929 | Concatenation of Array | C++ | Vector Resize and Copy | [`1929-concatenation-of-array.cpp`](./EASY/1929-concatenation-of-array.cpp) | `O(n)` | `O(1)` |
| 1961 | Check If String Is a Prefix of Array | C++ | Incremental Prefix Concatenation | [`1961-check-if-string-is-a-prefix-of-array.cpp`](./EASY/1961-check-if-string-is-a-prefix-of-array.cpp) | `O(S)` | `O(S)` |
| 2000 | Reverse Prefix of Word | Python | Find and Slice Reversal | [`2000-reverse-prefix-of-word.py`](./EASY/2000-reverse-prefix-of-word.py) | `O(n)` | `O(n)` |
| 2011 | Final Value of Variable After Performing Operations | Python | Single-Pass Summation | [`2011-final-value-of-variable-after-performing-operations.py`](./EASY/2011-final-value-of-variable-after-performing-operations.py) | `O(n)` | `O(1)` |
| 2053 | Kth Distinct String in an Array | Python | Frequency Counting with Order Preservation | [`2053-kth-distinct-string-in-an-array.py`](./EASY/2053-kth-distinct-string-in-an-array.py) | `O(n)` | `O(n)` |
| 2089 | Find Target Indices After Sorting Array | Python | Counting Without Sorting | [`2089-find-target-indices-after-sorting-array.py`](./EASY/2089-find-target-indices-after-sorting-array.py) | `O(n)` | `O(k)` |
| 2124 | Check if All A's Appears Before All B's | Python | Substring Check | [`2124-check-if-all-as-appears-before-all-bs.py`](./EASY/2124-check-if-all-as-appears-before-all-bs.py) | `O(n)` | `O(1)` |
| 2220 | Minimum Bit Flips to Convert Number | C++ | XOR Popcount | [`2220-minimum-bit-flips-to-convert-number.cpp`](./EASY/2220-minimum-bit-flips-to-convert-number.cpp) | `O(log(max(start, goal)))` | `O(1)` |
| 2235 | Add Two Integers | C++ | Direct Arithmetic | [`2235-add-two-integers.cpp`](./EASY/2235-add-two-integers.cpp) | `O(1)` | `O(1)` |
| 2243 | Calculate Digit Sum of a String | Python | Batched String Simulation | [`2243-calculate-digit-sum-of-a-string.py`](./EASY/2243-calculate-digit-sum-of-a-string.py) | `O(n)` | `O(n)` |
| 2325 | Decode the Message | Python | Hash Map Substitution Cipher | [`2325-decode-the-message.py`](./EASY/2325-decode-the-message.py) | `O(K + M)` | `O(M)` |
| 2418 | Sort the People | C++ | Hash Map + Descending Sort | [`2418-sort-the-people.cpp`](./EASY/2418-sort-the-people.cpp) ([opt](./optimized-solutions/EASY/2418-sort-the-people.cpp)) | `O(n log n)` | `O(n)` |
| 2469 | Convert the Temperature | C++ | Direct Formula Conversion | [`2469-convert-the-temperature.cpp`](./EASY/2469-convert-the-temperature.cpp) | `O(1)` | `O(1)` |
| 2553 | Separate the Digits in an Array | Python | String Digit Extraction | [`2553-separate-the-digits-in-an-array.py`](./EASY/2553-separate-the-digits-in-an-array.py) | `O(n * D)` | `O(n * D)` |
| 2652 | Sum Multiples | Python | Linear Divisibility Scan | [`2652-sum-multiples.py`](./EASY/2652-sum-multiples.py) | `O(n)` | `O(1)` |
| 2769 | Find the Maximum Achievable Number | C++ | Closed-Form Math | [`2769-find-the-maximum-achievable-number.cpp`](./EASY/2769-find-the-maximum-achievable-number.cpp) | `O(1)` | `O(1)` |
| 2778 | Sum of Squares of Special Elements  | Python | Divisor Index Check | [`2778-sum-of-squares-of-special-elements.py`](./EASY/2778-sum-of-squares-of-special-elements.py) | `O(n)` | `O(1)` |
| 2824 | Count Pairs Whose Sum is Less than Target | Python | Sorting + Two Pointers | [`2824-count-pairs-whose-sum-is-less-than-target.py`](./EASY/2824-count-pairs-whose-sum-is-less-than-target.py) | `O(n log n)` | `O(1)` |
| 2894 | Divisible and Non-divisible Sums Difference | Python | Linear Partition Sum | [`2894-divisible-and-non-divisible-sums-difference.py`](./EASY/2894-divisible-and-non-divisible-sums-difference.py) | `O(n)` | `O(1)` |
| 2974 | Minimum Number Game | Python | Sorting + Pairwise Swap | [`2974-minimum-number-game.py`](./EASY/2974-minimum-number-game.py) | `O(n log n)` | `O(n)` |
| 3105 | Longest Strictly Increasing or Strictly Decreasing Subarray | C++ | Single-Pass Run Tracking | [`3105-longest-strictly-increasing-or-strictly-decreasing-subarray.cpp`](./EASY/3105-longest-strictly-increasing-or-strictly-decreasing-subarray.cpp) | `O(n)` | `O(1)` |
| 3110 | Score of a String | Python | Adjacent ASCII Difference Sum | [`3110-score-of-a-string.py`](./EASY/3110-score-of-a-string.py) | `O(n)` | `O(1)` |
| 3190 | Find Minimum Operations to Make All Elements Divisible by Three | Python | Modulo Counting | [`3190-find-minimum-operations-to-make-all-elements-divisible-by-three.py`](./EASY/3190-find-minimum-operations-to-make-all-elements-divisible-by-three.py) | `O(n)` | `O(1)` |
| 3360 | Stone Removal Game | C++ | Precomputed Bitmask Lookup | [`3360-stone-removal-game.cpp`](./EASY/3360-stone-removal-game.cpp) | `O(1)` | `O(1)` |
| 3364 | Minimum Positive Sum Subarray  | Python | Nested Subarray Enumeration | [`3364-minimum-positive-sum-subarray.py`](./EASY/3364-minimum-positive-sum-subarray.py) | `O(n^2)` | `O(1)` |
| 3411 | Maximum Subarray With Equal Products | Python | Sliding Window + GCD | [`3411-maximum-subarray-with-equal-products.py`](./EASY/3411-maximum-subarray-with-equal-products.py) | `O(n * log(V))` | `O(1)` |
| 3498 | Reverse Degree of a String | C++ | Weighted Character Sum | [`3498-reverse-degree-of-a-string.cpp`](./EASY/3498-reverse-degree-of-a-string.cpp) | `O(n)` | `O(1)` |
| 3512 | Minimum Operations to Make Array Sum Divisible by K | Python | Modular Sum | [`3512-minimum-operations-to-make-array-sum-divisible-by-k.py`](./EASY/3512-minimum-operations-to-make-array-sum-divisible-by-k.py) | `O(n)` | `O(1)` |
| 3545 | Minimum Deletions for At Most K Distinct Characters | C++ | Frequency Counting + Greedy Sort | [`3545-minimum-deletions-for-at-most-k-distinct-characters.cpp`](./EASY/3545-minimum-deletions-for-at-most-k-distinct-characters.cpp) | `O(n)` | `O(1)` |
| 3668 | Restore Finishing Order | Python | Hash Set Filtering | [`3668-restore-finishing-order.py`](./EASY/3668-restore-finishing-order.py) | `O(n + m)` | `O(m)` |
| 3731 | Find Missing Elements | Python | Hash Set Range Scan | [`3731-find-missing-elements.py`](./EASY/3731-find-missing-elements.py) | `O(R + n)` | `O(n)` |
| 3736 | Minimum Moves to Equal Array Elements III | Python | Math Reduction | [`3736-minimum-moves-to-equal-array-elements-iii.py`](./EASY/3736-minimum-moves-to-equal-array-elements-iii.py) | `O(n)` | `O(1)` |
| 3783 | Mirror Distance of an Integer | Python | String Reversal Math | [`3783-mirror-distance-of-an-integer.py`](./EASY/3783-mirror-distance-of-an-integer.py) | `O(log10(n))` | `O(log10(n))` |
| 3794 | Reverse String Prefix | C++ | In-Place Prefix Swap | [`3794-reverse-string-prefix.cpp`](./EASY/3794-reverse-string-prefix.cpp) | `O(k)` | `O(1)` |
| 3842 | Toggle Light Bulbs | Python | Boolean Parity Array | [`3842-toggle-light-bulbs.py`](./EASY/3842-toggle-light-bulbs.py) | `O(n + M)` | `O(M)` |
| 3884 | First Matching Character From Both Ends | Python | Two-End Scan | [`3884-first-matching-character-from-both-ends.py`](./EASY/3884-first-matching-character-from-both-ends.py) | `O(n)` | `O(1)` |
| 3894 | Traffic Signal Color | Python | Direct Conditional Classification | [`3894-traffic-signal-color.py`](./EASY/3894-traffic-signal-color.py) | `O(1)` | `O(1)` |
| 3898 | Find the Degree of Each Vertex | Python | Adjacency Matrix Row Sum | [`3898-find-the-degree-of-each-vertex.py`](./EASY/3898-find-the-degree-of-each-vertex.py) | `O(n^2)` | `O(n)` |
| 3925 | Concatenate Array With Reverse | Python | Slice Reversal Concatenation | [`3925-concatenate-array-with-reverse.py`](./EASY/3925-concatenate-array-with-reverse.py) | `O(n)` | `O(n)` |
| 3945 | Digit Frequency Score | Python | Digit Extraction | [`3945-digit-frequency-score.py`](./EASY/3945-digit-frequency-score.py) | `O(log10(n))` | `O(1)` |
| 4061 | Minimum Queen Moves to Reach Target | C++ | Chessboard Geometry | [`4061-minimum-queen-moves-to-reach-target.cpp`](./EASY/4061-minimum-queen-moves-to-reach-target.cpp) | `O(1)` | `O(1)` |
| 4070 | Minimum Rotations to Dial a Number I | C++ | Circular Distance Greedy | [`4070-minimum-rotations-to-dial-a-number-i.cpp`](./EASY/4070-minimum-rotations-to-dial-a-number-i.cpp) | `O(\|s\|)` | `O(1)` |
| 4074 | Maximum Product Pair With Target Sum | C++ | Brute Force Pair Search | [`4074-maximum-product-pair-with-target-sum.cpp`](./EASY/4074-maximum-product-pair-with-target-sum.cpp) | `O(n^2)` | `O(1)` |
| 4078 | Three Fibonacci Sum | C++ | Precomputed Fibonacci Sliding Window | [`4078-three-fibonacci-sum.cpp`](./EASY/4078-three-fibonacci-sum.cpp) | `O(log(n))` | `O(log(n))` |
| 4083 | Minimum Deletions to Make Array Sharp | C++ | In-Place Vector Erase | [`4083-minimum-deletions-to-make-array-sharp.cpp`](./EASY/4083-minimum-deletions-to-make-array-sharp.cpp) ([opt](./optimized-solutions/EASY/4083-minimum-deletions-to-make-array-sharp.cpp)) | `O(n^2)` | `O(1)` |
| 4092 | Binary Digit Score | Python | Binary Popcount Comparison | [`4092-binary-digit-score.py`](./EASY/4092-binary-digit-score.py) | `O(log(max(a, b)))` | `O(log(max(a, b)))` |
| 4097 | Minimum Value of Merged Integers | C++ | Pairwise Decimal Concatenation | [`4097-minimum-value-of-merged-integers.cpp`](./EASY/4097-minimum-value-of-merged-integers.cpp) | `O(n * log10(M))` | `O(1)` |
| 4111 | Count Consistent Subarrays I | Python | Nested Subarray AND/Min Scan | [`4111-count-consistent-subarrays-i.py`](./EASY/4111-count-consistent-subarrays-i.py) | `O(n^2)` | `O(1)` |
| 4116 | Assign Umbrella on Rainy Days | C++ | Greedy Load Balancing | [`4116-assign-umbrella-on-rainy-days.cpp`](./EASY/4116-assign-umbrella-on-rainy-days.cpp) | `O(n)` | `O(n)` |
| 4120 | Count Dominant Elements | C++ | Local Neighbor Comparison | [`4120-count-dominant-elements.cpp`](./EASY/4120-count-dominant-elements.cpp) | `O(n)` | `O(1)` |
| 4125 | Find the Mirror Exception | Python | Linear Reverse Lookup | [`4125-find-the-mirror-exception.py`](./EASY/4125-find-the-mirror-exception.py) ([opt](./optimized-solutions/EASY/4125-find-the-mirror-exception.py)) | `O(n^2 * D)` | `O(D)` |
| 4134 | K-Step Array Simulation | Python | Direct k-Step Simulation | [`4134-k-step-array-simulation.py`](./EASY/4134-k-step-array-simulation.py) | `O(k * n)` | `O(n)` |
| 4139 | Longest Subsequence With Prime Differences I | C++ | Closed-Form Math | [`4139-longest-subsequence-with-prime-differences-i.cpp`](./EASY/4139-longest-subsequence-with-prime-differences-i.cpp) | `O(1)` | `O(1)` |
| 4144 | Sum of Subarray Extremum Ratios I | C++ | Nested Subarray Min/Max Scan | [`4144-sum-of-subarray-extremum-ratios-i.cpp`](./EASY/4144-sum-of-subarray-extremum-ratios-i.cpp) | `O(n^2)` | `O(1)` |
| 4148 | Total Character Score | C++ | Per-Character Frequency Counting | [`4148-total-character-score.cpp`](./EASY/4148-total-character-score.cpp) | `O(\|chars\| * \|word\|)` | `O(1)` |
| 4153 | Maximum Reachable Level | C++ | Level-by-Level Simulation | [`4153-maximum-reachable-level.cpp`](./EASY/4153-maximum-reachable-level.cpp) | `O(100 - x)` | `O(1)` |

</details>

### MEDIUM (90)

<details>
<summary>Show all 90 Medium solutions</summary>

| ID | Problem | Language | Algorithm / Topic | Solution | Time | Space |
| ---: | --- | --- | --- | --- | --- | --- |
| 5 | Longest Palindromic Substring | C++ | Expand Around Center | [`0005-longest-palindromic-substring.cpp`](./MEDIUM/0005-longest-palindromic-substring.cpp) | `O(n^2)` | `O(n)` |
| 6 | Zigzag Conversion | Python | Row-Wise Simulation | [`0006-zigzag-conversion.py`](./MEDIUM/0006-zigzag-conversion.py) | `O(n)` | `O(n)` |
| 11 | Container With Most Water | Python | Two Pointers Greedy | [`0011-container-with-most-water.py`](./MEDIUM/0011-container-with-most-water.py) | `O(n)` | `O(1)` |
| 15 | 3Sum | C++ | Sorting + Two Pointers | [`0015-3sum.cpp`](./MEDIUM/0015-3sum.cpp) | `O(n^2)` | `O(1)` |
| 22 | Generate Parentheses | Python | Backtracking | [`0022-generate-parentheses.py`](./MEDIUM/0022-generate-parentheses.py) | `O(4^n / sqrt(n))` | `O(n)` |
| 31 | Next Permutation | C++ | Lexicographic Pivot + Reverse | [`0031-next-permutation.cpp`](./MEDIUM/0031-next-permutation.cpp) | `O(n)` | `O(1)` |
| 39 | Combination Sum | Python | Backtracking (Unlimited Reuse) | [`0039-combination-sum.py`](./MEDIUM/0039-combination-sum.py) | `O(N^(T/M))` | `O(T/M)` |
| 40 | Combination Sum II | Python | Sorted Backtracking + Pruning | [`0040-combination-sum-ii.py`](./MEDIUM/0040-combination-sum-ii.py) | `O(2^n)` | `O(n)` |
| 43 | Multiply Strings | Python | Grade-School Digit Multiplication | [`0043-multiply-strings.py`](./MEDIUM/0043-multiply-strings.py) | `O(n * m)` | `O(n + m)` |
| 46 | Permutations | Python | Recursive Rotation Backtracking | [`0046-permutations.py`](./MEDIUM/0046-permutations.py) | `O(n * n!)` | `O(n * n!)` |
| 47 | Permutations II | Python | Iterative Insertion Deduplication | [`0047-permutations-ii.py`](./MEDIUM/0047-permutations-ii.py) | `O(n * n!)` | `O(n * n!)` |
| 53 | Maximum Subarray | C++ | 2-Row Tabulated DP (Kadane's Algorithm) | [`0053-maximum-subarray.cpp`](./MEDIUM/0053-maximum-subarray.cpp) | `O(n)` | `O(n)` |
| 62 | Unique Paths | C++ | 1D Rolling Dynamic Programming | [`0062-unique-paths.cpp`](./MEDIUM/0062-unique-paths.cpp) | `O(m * n)` | `O(n)` |
| 75 | Sort Colors | C++ | Dutch National Flag (3-Way Partition) | [`0075-sort-colors.cpp`](./MEDIUM/0075-sort-colors.cpp) | `O(n)` | `O(1)` |
| 216 | Combination Sum III | Python | Backtracking with Pruning | [`0216-combination-sum-iii.py`](./MEDIUM/0216-combination-sum-iii.py) | `O(C(9, k) * k)` | `O(k)` |
| 260 | Single Number III | C++ | Hash Map Frequency Counting | [`0260-single-number-iii.cpp`](./MEDIUM/0260-single-number-iii.cpp) ([opt](./optimized-solutions/MEDIUM/0260-single-number-iii.cpp)) | `O(n)` | `O(n)` |
| 319 | Bulb Switcher | C++ | Perfect Squares Count (Math) | [`0319-bulb-switcher.cpp`](./MEDIUM/0319-bulb-switcher.cpp) | `O(1)` | `O(1)` |
| 438 | Find All Anagrams in a String | C++ | Fixed Sliding Window Frequency Array | [`0438-find-all-anagrams-in-a-string.cpp`](./MEDIUM/0438-find-all-anagrams-in-a-string.cpp) | `O(n)` | `O(1)` |
| 567 | Permutation in String | Python | Fixed Sliding Window Hash Map | [`0567-permutation-in-string.py`](./MEDIUM/0567-permutation-in-string.py) | `O(n)` | `O(1)` |
| 633 | Sum of Square Numbers | C++ | Fermat's Two-Square Theorem | [`0633-sum-of-square-numbers.cpp`](./MEDIUM/0633-sum-of-square-numbers.cpp) | `O(sqrt(c))` | `O(1)` |
| 784 | Letter Case Permutation | Python | Backtracking | [`0784-letter-case-permutation.py`](./MEDIUM/0784-letter-case-permutation.py) | `O(n * 2^n)` | `O(n * 2^n)` |
| 877 | Stone Game | C++ | Parity Invariant (Game Theory) | [`0877-stone-game.cpp`](./MEDIUM/0877-stone-game.cpp) | `O(1)` | `O(1)` |
| 885 | Spiral Matrix III | C++ | Spiral Simulation | [`0885-spiral-matrix-iii.cpp`](./MEDIUM/0885-spiral-matrix-iii.cpp) | `O(max(rows, cols)^2)` | `O(rows * cols)` |
| 894 | All Possible Full Binary Trees | C++ | Memoized Recursive Partitioning | [`0894-all-possible-full-binary-trees.cpp`](./MEDIUM/0894-all-possible-full-binary-trees.cpp) | `O(2^(n/2))` | `O(n * 2^(n/2))` |
| 921 | Minimum Add to Make Parentheses Valid | C++ | Greedy Balance Counter | [`0921-minimum-add-to-make-parentheses-valid.cpp`](./MEDIUM/0921-minimum-add-to-make-parentheses-valid.cpp) | `O(n)` | `O(1)` |
| 950 | Reveal Cards In Increasing Order | Python | Reverse Simulation | [`0950-reveal-cards-in-increasing-order.py`](./MEDIUM/0950-reveal-cards-in-increasing-order.py) | `O(n log n)` | `O(n)` |
| 1038 | Binary Search Tree to Greater Sum Tree | Python | Reverse In-Order DFS | [`1038-binary-search-tree-to-greater-sum-tree.py`](./MEDIUM/1038-binary-search-tree-to-greater-sum-tree.py) | `O(n)` | `O(h)` |
| 1043 | Partition Array for Maximum Sum | C++ | Bottom-Up 1D Dynamic Programming | [`1043-partition-array-for-maximum-sum.cpp`](./MEDIUM/1043-partition-array-for-maximum-sum.cpp) | `O(n * k)` | `O(n)` |
| 1140 | Stone Game II | C++ | Suffix Sums + Bottom-Up Minimax DP | [`1140-stone-game-ii.cpp`](./MEDIUM/1140-stone-game-ii.cpp) | `O(n^3)` | `O(n^2)` |
| 1190 | Reverse Substrings Between Each Pair of Parentheses | Python | Wormhole Portal Traversal | [`1190-reverse-substrings-between-each-pair-of-parentheses.py`](./MEDIUM/1190-reverse-substrings-between-each-pair-of-parentheses.py) | `O(n)` | `O(n)` |
| 1201 | Ugly Number III | Python | Binary Search + Inclusion-Exclusion | [`1201-ugly-number-iii.py`](./MEDIUM/1201-ugly-number-iii.py) | `O(log(2e9))` | `O(1)` |
| 1202 | Smallest String With Swaps | Python | Union-Find + Counting Sort | [`1202-smallest-string-with-swaps.py`](./MEDIUM/1202-smallest-string-with-swaps.py) | `O((V + E) * alpha(V) + V)` | `O(V)` |
| 1277 | Count Square Submatrices with All Ones | C++ | In-Place 2D Dynamic Programming | [`1277-count-square-submatrices-with-all-ones.cpp`](./MEDIUM/1277-count-square-submatrices-with-all-ones.cpp) | `O(m * n)` | `O(1)` |
| 1282 | Group the People Given the Group Size They Belong To | C++ | Greedy Bucket Flushing | [`1282-group-the-people-given-the-group-size-they-belong-to.cpp`](./MEDIUM/1282-group-the-people-given-the-group-size-they-belong-to.cpp) | `O(n)` | `O(n)` |
| 1492 | The kth Factor of n | Python | Trial Division + Sort | [`1492-the-kth-factor-of-n.py`](./MEDIUM/1492-the-kth-factor-of-n.py) | `O(sqrt(n) log(sqrt(n)))` | `O(sqrt(n))` |
| 1561 | Maximum Number of Coins You Can Get | C++ | Sorting + Greedy Deque | [`1561-maximum-number-of-coins-you-can-get.cpp`](./MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp) ([opt](./optimized-solutions/MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp)) | `O(n log n)` | `O(n)` |
| 1641 | Count Sorted Vowel Strings | Python | Combinatorics (Stars and Bars) | [`1641-count-sorted-vowel-strings.py`](./MEDIUM/1641-count-sorted-vowel-strings.py) | `O(1)` | `O(1)` |
| 1689 | Partitioning Into Minimum Number Of Deci-Binary Numbers | Python | Greedy Maximum Digit | [`1689-partitioning-into-minimum-number-of-deci-binary-numbers.py`](./MEDIUM/1689-partitioning-into-minimum-number-of-deci-binary-numbers.py) | `O(n)` | `O(1)` |
| 1769 | Minimum Number of Operations to Move All Balls to Each Box | Python | Prefix & Suffix Sweep | [`1769-minimum-number-of-operations-to-move-all-balls-to-each-box.py`](./MEDIUM/1769-minimum-number-of-operations-to-move-all-balls-to-each-box.py) | `O(n)` | `O(n)` |
| 1828 | Queries on Number of Points Inside a Circle | C++ | Squared Euclidean Distance Check | [`1828-queries-on-number-of-points-inside-a-circle.cpp`](./MEDIUM/1828-queries-on-number-of-points-inside-a-circle.cpp) | `O(q * p)` | `O(q)` |
| 1992 | Find All Groups of Farmland | Python | Matrix Corner Detection | [`1992-find-all-groups-of-farmland.py`](./MEDIUM/1992-find-all-groups-of-farmland.py) | `O(m * n)` | `O(m * n)` |
| 2044 | Count Number of Maximum Bitwise-OR Subsets | Python | Subset Backtracking | [`2044-count-number-of-maximum-bitwise-or-subsets.py`](./MEDIUM/2044-count-number-of-maximum-bitwise-or-subsets.py) | `O(2^n)` | `O(n)` |
| 2161 | Partition Array According to Given Pivot | C++ | Two-Pass Three-Way Partition | [`2161-partition-array-according-to-given-pivot.cpp`](./MEDIUM/2161-partition-array-according-to-given-pivot.cpp) | `O(n)` | `O(n)` |
| 2221 | Find Triangular Sum of an Array | Python | Binomial Coefficients Mod 10 | [`2221-find-triangular-sum-of-an-array.py`](./MEDIUM/2221-find-triangular-sum-of-an-array.py) | `O(n)` | `O(1)` |
| 2256 | Minimum Average Difference | Python | Prefix / Suffix Sum Scan | [`2256-minimum-average-difference.py`](./MEDIUM/2256-minimum-average-difference.py) | `O(n)` | `O(1)` |
| 2265 | Count Nodes Equal to Average of Subtree | C++ | Post-Order DFS (Sum & Count) | [`2265-count-nodes-equal-to-average-of-subtree.cpp`](./MEDIUM/2265-count-nodes-equal-to-average-of-subtree.cpp) | `O(n)` | `O(h)` |
| 2295 | Replace Elements in an Array | C++ | Reverse Operation Chaining | [`2295-replace-elements-in-an-array.cpp`](./MEDIUM/2295-replace-elements-in-an-array.cpp) | `O(n + m)` | `O(m)` |
| 2396 | Strictly Palindromic Number | C++ | Mathematical Proof / Constant Return | [`2396-strictly-palindromic-number.cpp`](./MEDIUM/2396-strictly-palindromic-number.cpp) | `O(1)` | `O(1)` |
| 2433 | Find The Original Array of Prefix Xor | C++ | Adjacent Prefix XOR Inversion | [`2433-find-the-original-array-of-prefix-xor.cpp`](./MEDIUM/2433-find-the-original-array-of-prefix-xor.cpp) | `O(n)` | `O(n)` |
| 2442 | Count Number of Distinct Integers After Reverse Operations | Python | Hash Set + String Reversal | [`2442-count-number-of-distinct-integers-after-reverse-operations.py`](./MEDIUM/2442-count-number-of-distinct-integers-after-reverse-operations.py) | `O(n * D)` | `O(n)` |
| 2523 | Closest Prime Numbers in Range | Python | Sieve of Eratosthenes | [`2523-closest-prime-numbers-in-range.py`](./MEDIUM/2523-closest-prime-numbers-in-range.py) | `O(R log log R)` | `O(R)` |
| 2567 | Minimum Score by Changing Two Elements | Python | Order Statistics Selection | [`2567-minimum-score-by-changing-two-elements.py`](./MEDIUM/2567-minimum-score-by-changing-two-elements.py) | `O(n)` | `O(1)` |
| 2914 | Minimum Number of Changes to Make Binary String Beautiful | Python | Pairwise Parity Check | [`2914-minimum-number-of-changes-to-make-binary-string-beautiful.py`](./MEDIUM/2914-minimum-number-of-changes-to-make-binary-string-beautiful.py) | `O(n)` | `O(1)` |
| 3561 | Resulting String After Adjacent Removals | Python | Stack Cancellation | [`3561-resulting-string-after-adjacent-removals.py`](./MEDIUM/3561-resulting-string-after-adjacent-removals.py) | `O(n)` | `O(n)` |
| 3693 | Climbing Stairs II | Python | Top-Down Memoized DP | [`3693-climbing-stairs-ii.py`](./MEDIUM/3693-climbing-stairs-ii.py) | `O(n)` | `O(n)` |
| 3732 | Maximum Product of Three Elements After One Replacement | Python | Top-2 Magnitude Greedy | [`3732-maximum-product-of-three-elements-after-one-replacement.py`](./MEDIUM/3732-maximum-product-of-three-elements-after-one-replacement.py) | `O(n)` | `O(1)` |
| 3738 | Longest Non-Decreasing Subarray After Replacing at Most One Element | Python | Prefix & Suffix Run DP | [`3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element.py`](./MEDIUM/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element.py) | `O(n)` | `O(n)` |
| 3751 | Total Waviness of Numbers in Range I | C++ | Direct Digit Peak/Valley Enumeration | [`3751-total-waviness-of-numbers-in-range-i.cpp`](./MEDIUM/3751-total-waviness-of-numbers-in-range-i.cpp) | `O(R * D)` | `O(D)` |
| 3760 | Maximum Substrings With Distinct Start | Python | Distinct Character Count | [`3760-maximum-substrings-with-distinct-start.py`](./MEDIUM/3760-maximum-substrings-with-distinct-start.py) | `O(n)` | `O(1)` |
| 3857 | Minimum Cost to Split into Ones | C++ | Closed-Form Math | [`3857-minimum-cost-to-split-into-ones.cpp`](./MEDIUM/3857-minimum-cost-to-split-into-ones.cpp) | `O(1)` | `O(1)` |
| 3872 | Longest Arithmetic Sequence After Changing At Most One Element | Python | Difference-Array Prefix/Suffix DP | [`3872-longest-arithmetic-sequence-after-changing-at-most-one-element.py`](./MEDIUM/3872-longest-arithmetic-sequence-after-changing-at-most-one-element.py) | `O(n)` | `O(n)` |
| 3946 | Maximum Number of Items From Sale I | Python | Multiple Counting + 0/1 Knapsack | [`3946-maximum-number-of-items-from-sale-i.py`](./MEDIUM/3946-maximum-number-of-items-from-sale-i.py) | `O(F log F + n * budget)` | `O(F + budget)` |
| 3947 | Maximum Number of Items From Sale II | Python | Min-Heap Greedy + Divisor Counting | [`3947-maximum-number-of-items-from-sale-ii.py`](./MEDIUM/3947-maximum-number-of-items-from-sale-ii.py) | `O(F log F + n log n)` | `O(F + n)` |
| 3983 | Subsequence After One Replacement | Python | Prefix & Suffix Subsequence Matching | [`3983-subsequence-after-one-replacement.py`](./MEDIUM/3983-subsequence-after-one-replacement.py) | `O(n + m)` | `O(n)` |
| 4084 | Last Visited Cell in a Directional Grid | C++ | Grid Walk Simulation | [`4084-last-visited-cell-in-a-directional-grid.cpp`](./MEDIUM/4084-last-visited-cell-in-a-directional-grid.cpp) | `O(m * n)` | `O(m * n)` |
| 4093 | Maximize Sum After At Most K Digit Rearrangements | Python | Greedy Digit Sort Gains | [`4093-maximize-sum-after-at-most-k-digit-rearrangements.py`](./MEDIUM/4093-maximize-sum-after-at-most-k-digit-rearrangements.py) | `O(n * D log D + n log n)` | `O(n)` |
| 4102 | Count Valid Substrings I | C++ | Sliding Window Substring Count | [`4102-count-valid-substrings-i.cpp`](./MEDIUM/4102-count-valid-substrings-i.cpp) | `O(n)` | `O(1)` |
| 4103 | Remove Elements by Type and Color | C++ | Run-Length Stack | [`4103-remove-elements-by-type-and-color.cpp`](./MEDIUM/4103-remove-elements-by-type-and-color.cpp) | `O(n)` | `O(n)` |
| 4106 | Find Mismatched Segments Between Two Strings | Python | Two-String Segment Scan | [`4106-find-mismatched-segments-between-two-strings.py`](./MEDIUM/4106-find-mismatched-segments-between-two-strings.py) | `O(n)` | `O(n)` |
| 4107 | Count Valid Suffix Sorts I | Python | Suffix Frequency & Monotonicity Scan | [`4107-count-valid-suffix-sorts-i.py`](./MEDIUM/4107-count-valid-suffix-sorts-i.py) | `O(n + V)` | `O(V)` |
| 4113 | Game of Divisible Sums | Python | Space-Optimized Game DP | [`4113-game-of-divisible-sums.py`](./MEDIUM/4113-game-of-divisible-sums.py) | `O(n)` | `O(1)` |
| 4117 | Minimum Range After Sum Operations | C++ | Sorting Case Analysis | [`4117-minimum-range-after-sum-operations.cpp`](./MEDIUM/4117-minimum-range-after-sum-operations.cpp) | `O(1)` | `O(1)` |
| 4118 | Minimum Operations to Make Mountain Array I | C++ | Prefix/Suffix Value-State DP | [`4118-minimum-operations-to-make-mountain-array-i.cpp`](./MEDIUM/4118-minimum-operations-to-make-mountain-array-i.cpp) | `O(n * V)` | `O(n * V)` |
| 4121 | Minimum Cost to Make All Array Elements Equal | C++ | Contiguous Plateau Cost Scan | [`4121-minimum-cost-to-make-all-array-elements-equal.cpp`](./MEDIUM/4121-minimum-cost-to-make-all-array-elements-equal.cpp) | `O(n)` | `O(1)` |
| 4122 | Earliest Signal Activation Times | C++ | Multi-Signal Dijkstra | [`4122-earliest-signal-activation-times.cpp`](./MEDIUM/4122-earliest-signal-activation-times.cpp) | `O((V + E) log V)` | `O(V + E)` |
| 4126 | Count Valid K-Distance Strings | Python | Modular Exponentiation | [`4126-count-valid-k-distance-strings.py`](./MEDIUM/4126-count-valid-k-distance-strings.py) | `O(log n)` | `O(1)` |
| 4127 | Maximum Billboard Revenue | Python | Binary Search + State DP | [`4127-maximum-billboard-revenue.py`](./MEDIUM/4127-maximum-billboard-revenue.py) | `O(n log n)` | `O(n)` |
| 4130 | Time Needed to Receive Candy | C++ | Greedy Batch Simulation | [`4130-time-needed-to-receive-candy.cpp`](./MEDIUM/4130-time-needed-to-receive-candy.cpp) | `O(numChildren)` | `O(1)` |
| 4131 | Decrypt the Message | C++ | Token Parsing + Caesar Shift | [`4131-decrypt-the-message.cpp`](./MEDIUM/4131-decrypt-the-message.cpp) | `O(n)` | `O(n)` |
| 4132 | Valid Prefix Sum Rearrangement | C++ | Sorting + Single-Swap Avoidance | [`4132-valid-prefix-sum-rearrangement.cpp`](./MEDIUM/4132-valid-prefix-sum-rearrangement.cpp) | `O(n log n)` | `O(1)` |
| 4135 | Minimum Steps to Target Cell | Python | Multi-Source BFS | [`4135-minimum-steps-to-target-cell.py`](./MEDIUM/4135-minimum-steps-to-target-cell.py) | `O(m * n)` | `O(m * n)` |
| 4136 | Minimum Operations to Make Array Palindromic | Python | Union-Find Mirror Equivalence | [`4136-minimum-operations-to-make-array-palindromic.py`](./MEDIUM/4136-minimum-operations-to-make-array-palindromic.py) | `O(n * alpha(n))` | `O(n)` |
| 4140 | Count Pairs With Equal Digit Sum and Index Gap | C++ | Digit-Sum Frequency Array | [`4140-count-pairs-with-equal-digit-sum-and-index-gap.cpp`](./MEDIUM/4140-count-pairs-with-equal-digit-sum-and-index-gap.cpp) | `O(n * log10(M))` | `O(1)` |
| 4141 | Longest Subsequence With Prime Differences II | C++ | Sieve Bitset + Quadratic DP | [`4141-longest-subsequence-with-prime-differences-ii.cpp`](./MEDIUM/4141-longest-subsequence-with-prime-differences-ii.cpp) | `O(N log log N + n^2)` | `O(N + n)` |
| 4145 | Count Subarrays With Exactly Two Equal Endpoints | C++ | Last-Occurrence Ordered Map Scan | [`4145-count-subarrays-with-exactly-two-equal-endpoints.cpp`](./MEDIUM/4145-count-subarrays-with-exactly-two-equal-endpoints.cpp) | `O(n log n)` | `O(n)` |
| 4146 | Maximum Score With Switching and Decay Penalties I | C++ | 3D State-Transition Dynamic Programming | [`4146-maximum-score-with-switching-and-decay-penalties-i.cpp`](./MEDIUM/4146-maximum-score-with-switching-and-decay-penalties-i.cpp) | `O(n^2)` | `O(n^2)` |
| 4149 | Sum of Subarray Extremum Ratios III | C++ | Equal-Value Run Length Counting | [`4149-sum-of-subarray-extremum-ratios-iii.cpp`](./MEDIUM/4149-sum-of-subarray-extremum-ratios-iii.cpp) | `O(n)` | `O(1)` |
| 4150 | Count Good Arrays | C++ | 1D Rolling Dynamic Programming | [`4150-count-good-arrays.cpp`](./MEDIUM/4150-count-good-arrays.cpp) | `O(n * M)` | `O(M)` |
| 4154 | Permutation Difference Between Two Strings II | C++ | Per-Character Position Queue Matching | [`4154-permutation-difference-between-two-strings-ii.cpp`](./MEDIUM/4154-permutation-difference-between-two-strings-ii.cpp) | `O(n)` | `O(n)` |
| 4155 | Number of Subarrays With Bitwise AND Equal to GCD I | C++ | Compressed (AND, GCD) Suffix Ranges | [`4155-number-of-subarrays-with-bitwise-and-equal-to-gcd-i.cpp`](./MEDIUM/4155-number-of-subarrays-with-bitwise-and-equal-to-gcd-i.cpp) | `O(n log M)` | `O(log M)` |

</details>

### HARD (31)

<details>
<summary>Show all 31 Hard solutions</summary>

| ID | Problem | Language | Algorithm / Topic | Solution | Time | Space |
| ---: | --- | --- | --- | --- | --- | --- |
| 37 | Sudoku Solver | C++ | Constraint Backtracking | [`0037-sudoku-solver.cpp`](./HARD/0037-sudoku-solver.cpp) | `O(9^(empty))` | `O(empty)` |
| 68 | Text Justification | C++ | Greedy Line Packing | [`0068-text-justification.cpp`](./HARD/0068-text-justification.cpp) | `O(n * maxWidth)` | `O(n * maxWidth)` |
| 123 | Best Time to Buy and Sell Stock III | C++ | Prefix-Suffix Profit Split | [`0123-best-time-to-buy-and-sell-stock-iii.cpp`](./HARD/0123-best-time-to-buy-and-sell-stock-iii.cpp) | `O(n)` | `O(n)` |
| 458 | Poor Pigs | C++ | Information-Theoretic Logarithm | [`0458-poor-pigs.cpp`](./HARD/0458-poor-pigs.cpp) ([opt](./optimized-solutions/HARD/0458-poor-pigs.cpp)) | `O(1)` | `O(1)` |
| 732 | My Calendar III | C++ | Sweep-Line Difference Map | [`0732-my-calendar-iii.cpp`](./HARD/0732-my-calendar-iii.cpp) | `O(n^2)` | `O(n)` |
| 761 | Special Binary String | Python | Recursive Divide & Sort | [`0761-special-binary-string.py`](./HARD/0761-special-binary-string.py) | `O(n^2)` | `O(n)` |
| 1028 | Recover a Tree From Preorder Traversal | C++ | Preorder DFS with Depth Tracking | [`1028-recover-a-tree-from-preorder-traversal.cpp`](./HARD/1028-recover-a-tree-from-preorder-traversal.cpp) | `O(n)` | `O(h)` |
| 1096 | Brace Expansion II | C++ | Recursive Descent Parsing + Set Cartesian Product | [`1096-brace-expansion-ii.cpp`](./HARD/1096-brace-expansion-ii.cpp) | `O(n * 2^n)` | `O(2^n)` |
| 1255 | Maximum Score Words Formed by Letters | C++ | Bitmask Subset Enumeration | [`1255-maximum-score-words-formed-by-letters.cpp`](./HARD/1255-maximum-score-words-formed-by-letters.cpp) | `O(2^W * (W * L + 26))` | `O(1)` |
| 1402 | Reducing Dishes | C++ | Sorting + Greedy Reverse Prefix Sum | [`1402-reducing-dishes.cpp`](./HARD/1402-reducing-dishes.cpp) | `O(n log n)` | `O(1)` |
| 1411 | Number of Ways to Paint N × 3 Grid | C++ | Space-Optimized State DP (2-Color vs 3-Color Rows) | [`1411-number-of-ways-to-paint-n-3-grid.cpp`](./HARD/1411-number-of-ways-to-paint-n-3-grid.cpp) | `O(n)` | `O(1)` |
| 1526 | Minimum Number of Increments on Subarrays to Form a Target Array | C++ | Greedy Positive Difference Sum | [`1526-minimum-number-of-increments-on-subarrays-to-form-a-target-array.cpp`](./HARD/1526-minimum-number-of-increments-on-subarrays-to-form-a-target-array.cpp) | `O(n)` | `O(1)` |
| 1611 | Minimum One Bit Operations to Make Integers Zero | Python | Recursive Gray Code Reduction | [`1611-minimum-one-bit-operations-to-make-integers-zero.py`](./HARD/1611-minimum-one-bit-operations-to-make-integers-zero.py) | `O(log n)` | `O(log n)` |
| 1931 | Painting a Grid With Three Different Colors | C++ | Base-3 Column Pattern Bitmask DP | [`1931-painting-a-grid-with-three-different-colors.cpp`](./HARD/1931-painting-a-grid-with-three-different-colors.cpp) | `O(n * 3^(2m))` | `O(n * 3^m + 3^(2m))` |
| 2076 | Process Restricted Friend Requests | C++ | Union-Find with Restriction Check | [`2076-process-restricted-friend-requests.cpp`](./HARD/2076-process-restricted-friend-requests.cpp) | `O(Q * (alpha(n) + R))` | `O(n + Q)` |
| 2088 | Count Fertile Pyramids in a Land | C++ | Two-Pass 2D Dynamic Programming | [`2088-count-fertile-pyramids-in-a-land.cpp`](./HARD/2088-count-fertile-pyramids-in-a-land.cpp) | `O(m * n)` | `O(m * n)` |
| 2392 | Build a Matrix With Conditions | C++ | DFS Topological Sort | [`2392-build-a-matrix-with-conditions.cpp`](./HARD/2392-build-a-matrix-with-conditions.cpp) | `O(k^2 + R + C)` | `O(k^2 + R + C)` |
| 3266 | Final Array State After K Multiplication Operations II | C++ | Min-Heap + Modular Exponentiation | [`3266-final-array-state-after-k-multiplication-operations-ii.cpp`](./HARD/3266-final-array-state-after-k-multiplication-operations-ii.cpp) | `O(n log n + n log k)` | `O(n)` |
| 3530 | Maximum Profit from Valid Topological Order in DAG | C++ | Bitmask DP over Topological States | [`3530-maximum-profit-from-valid-topological-order-in-dag.cpp`](./HARD/3530-maximum-profit-from-valid-topological-order-in-dag.cpp) | `O(n * 2^n)` | `O(2^n)` |
| 4081 | Prime Subset Selection II | Python | Sieve + 0/1 Subset Knapsack DP | [`4081-prime-subset-selection-ii.py`](./HARD/4081-prime-subset-selection-ii.py) | `O(L log log L + P * s^2)` | `O(s^2)` |
| 4105 | Repeated String Match II | Python | Bounded Repetition Substring Check | [`4105-repeated-string-match-ii.py`](./HARD/4105-repeated-string-match-ii.py) | `O((\|a\| + \|b\|) * min(x, \|a\|))` | `O(\|a\| * min(x, \|a\|) + \|b\| * y)` |
| 4109 | Count Valid Suffix Sorts II | Python | Z-Algorithm + Sliding Window Frequency | [`4109-count-valid-suffix-sorts-ii.py`](./HARD/4109-count-valid-suffix-sorts-ii.py) | `O(n + m + V)` | `O(n + m + V)` |
| 4114 | Count Consistent Subarrays II | Python | Monotonic Stack + Bitwise-AND States + Binary Search | [`4114-count-consistent-subarrays-ii.py`](./HARD/4114-count-consistent-subarrays-ii.py) | `O(n log B log n)` | `O(n)` |
| 4119 | Minimum Set Bits in a Valid Integer | C++ | Sliding Window + SOS Bitmask DP | [`4119-minimum-set-bits-in-a-valid-integer.cpp`](./HARD/4119-minimum-set-bits-in-a-valid-integer.cpp) | `O(n * B + B * 2^B)` | `O(2^B)` |
| 4128 | Weighted Range Sum Queries | Python | Dual Fenwick Trees (BIT) | [`4128-weighted-range-sum-queries.py`](./HARD/4128-weighted-range-sum-queries.py) | `O((n + q) log n)` | `O(n)` |
| 4133 | Longest Mirror Subsequence | C++ | Bitset Subset-Sum DP | [`4133-longest-mirror-subsequence.cpp`](./HARD/4133-longest-mirror-subsequence.cpp) | `O(n * K * W)` | `O(K * W)` |
| 4137 | Sort Array Using Prefix Reversals II | Python | Dijkstra on Permutation Graph | [`4137-sort-array-using-prefix-reversals-ii.py`](./HARD/4137-sort-array-using-prefix-reversals-ii.py) | `O(n! * m * log(n!))` | `O(n!)` |
| 4142 | Smallest Balanced Split Queries | C++ | Character Interval Endpoint Median | [`4142-smallest-balanced-split-queries.cpp`](./HARD/4142-smallest-balanced-split-queries.cpp) | `O(\|s\| + Q * A log A)` | `O(Q)` |
| 4147 | Sum of Subarray Extremum Ratios II | C++ | Divide and Conquer + Two Pointers + Prefix Sums | [`4147-sum-of-subarray-extremum-ratios-ii.cpp`](./HARD/4147-sum-of-subarray-extremum-ratios-ii.cpp) | `O(n log n)` | `O(n)` |
| 4151 | Sum of Subarray Extremum Ratios IV | C++ | Monotonic Stack + Sparse Table + Binary Search | [`4151-sum-of-subarray-extremum-ratios-iv.cpp`](./HARD/4151-sum-of-subarray-extremum-ratios-iv.cpp) | `O(n log n + n * Q log n)` | `O(n log n)` |
| 4156 | Number of Subarrays With Bitwise AND Equal to GCD II | C++ | Offline Queries + Lazy Segment Tree + Compressed (AND, GCD) Ranges | [`4156-number-of-subarrays-with-bitwise-and-equal-to-gcd-ii.cpp`](./HARD/4156-number-of-subarrays-with-bitwise-and-equal-to-gcd-ii.cpp) | `O((n log M + q) log n)` | `O(n + q)` |

</details>
<!-- END:INDEX -->

---

## Why I Keep My First Accepted Code

Not every file in `EASY/`, `MEDIUM/`, or `HARD/` is the textbook optimal solution — some are brute-force passes or contest code that got Accepted under pressure. Keeping those first accepted submissions untouched (and putting cleaner/faster rewrites in [`optimized-solutions/`](./optimized-solutions)) makes it easy to track how my problem-solving has improved over time.

---

## Adding New Solutions

1. Drop the exact accepted file into `EASY/`, `MEDIUM/`, or `HARD/` named as `<4-digit-id>-<slug>.<cpp|py>`.
2. Add its entry to [`metadata/solutions.json`](./metadata/solutions.json).
3. Run the scripts to update the README and check everything before committing:
   ```bash
   python scripts/generate_readme.py
   python scripts/validate_repository.py --cpp
   python -m unittest discover -s tests -v
   ```

More details are in [CONTRIBUTING.md](./CONTRIBUTING.md).

> **Note on Licensing:** The [MIT License](./LICENSE) applies only to my solution code, scripts, and notes here. LeetCode problem statements belong to LeetCode and aren't copied into this repo.
