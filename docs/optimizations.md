# Algorithmic Optimizations Guide

> **Policy Notice:** Every file under `EASY/`, `MEDIUM/`, and `HARD/` preserves the original accepted LeetCode submission algorithm. All optimized alternatives below live separately in [`optimized-solutions/`](../optimized-solutions) and are verified by local unit tests in [`tests/test_repository.py`](../tests/test_repository.py). **They have not been separately submitted to LeetCode unless explicitly stated.**

## Summary Comparison

| Problem | Original Accepted File | Original Time / Space | Limitation | Optimized Alternative | Optimized Time / Space |
| --- | --- | --- | --- | --- | --- |
| 1. Two Sum | [0001-two-sum.cpp](../EASY/0001-two-sum.cpp) | $O(n^2)$ / $O(1)$ | Quadratic scan; `int` addition risk near limits | [0001-two-sum.cpp](../optimized-solutions/EASY/0001-two-sum.cpp) | $O(n)$ / $O(n)$ |
| 35. Search Insert Position | [0035-search-insert-position.cpp](../EASY/0035-search-insert-position.cpp) | $O(n)$ / $O(1)$ | Linear scan ignores sorted order | [0035-search-insert-position.cpp](../optimized-solutions/EASY/0035-search-insert-position.cpp) | $O(\log n)$ / $O(1)$ |
| 771. Jewels and Stones | [0771-jewels-and-stones.cpp](../EASY/0771-jewels-and-stones.cpp) | $O(\|J\|\cdot\|S\|)$ / $O(1)$ | Rescans `stones` for each jewel | [0771-jewels-and-stones.cpp](../optimized-solutions/EASY/0771-jewels-and-stones.cpp) | $O(\|J\| + \|S\|)$ / $O(1)$ |
| 977. Squares of a Sorted Array | [0977-squares-of-a-sorted-array.cpp](../EASY/0977-squares-of-a-sorted-array.cpp) | $O(n \log n)$ / $O(\log n)$ | Sorts output instead of merging two sorted ends | [0977-squares-of-a-sorted-array.cpp](../optimized-solutions/EASY/0977-squares-of-a-sorted-array.cpp) | $O(n)$ / $O(n)$ |
| 1207. Unique Number of Occurrences | [1207-unique-number-of-occurrences.cpp](../EASY/1207-unique-number-of-occurrences.cpp) | $O(n \log n)$ / $O(n)$ | Sorts both values and counts; mutates input | [1207-unique-number-of-occurrences.cpp](../optimized-solutions/EASY/1207-unique-number-of-occurrences.cpp) | $O(n)$ / $O(n)$ |
| 1385. Find the Distance Value | [1385-find-the-distance-value-between-two-arrays.py](../EASY/1385-find-the-distance-value-between-two-arrays.py) | $O(n \cdot m)$ / $O(1)$ | Quadratic comparison across both arrays | [1385-find-the-distance-value-between-two-arrays.py](../optimized-solutions/EASY/1385-find-the-distance-value-between-two-arrays.py) | $O((n+m)\log m)$ / $O(m)$ |
| 1512. Number of Good Pairs | [1512-number-of-good-pairs.cpp](../EASY/1512-number-of-good-pairs.cpp) | $O(n^2)$ / $O(1)$ | Double loop over all pairs | [1512-number-of-good-pairs.cpp](../optimized-solutions/EASY/1512-number-of-good-pairs.cpp) | $O(n)$ / $O(n)$ |
| 2418. Sort the People | [2418-sort-the-people.cpp](../EASY/2418-sort-the-people.cpp) | $O(n \log n)$ / $O(n)$ | Hash map overhead, mutates inputs, collides on ties | [2418-sort-the-people.cpp](../optimized-solutions/EASY/2418-sort-the-people.cpp) | $O(n \log n)$ / $O(n)$ |
| 4083. Minimum Deletions to Make Array Sharp | [4083-minimum-deletions-to-make-array-sharp.cpp](../EASY/4083-minimum-deletions-to-make-array-sharp.cpp) | $O(n^2)$ / $O(1)$ | Calls `vector::erase` in a loop ($O(n)$ shift per erase) | [4083-minimum-deletions-to-make-array-sharp.cpp](../optimized-solutions/EASY/4083-minimum-deletions-to-make-array-sharp.cpp) | $O(n)$ / $O(1)$ |
| 4125. Find the Mirror Exception | [4125-find-the-mirror-exception.py](../EASY/4125-find-the-mirror-exception.py) | $O(n^2 \cdot d)$ / $O(d)$ | Linear list scan `in nums` per element | [4125-find-the-mirror-exception.py](../optimized-solutions/EASY/4125-find-the-mirror-exception.py) | $O(n \cdot d)$ / $O(n)$ |
| 260. Single Number III | [0260-single-number-iii.cpp](../MEDIUM/0260-single-number-iii.cpp) | $O(n)$ / $O(n)$ | Uses linear auxiliary hash map memory | [0260-single-number-iii.cpp](../optimized-solutions/MEDIUM/0260-single-number-iii.cpp) | $O(n)$ / $O(1)$ |
| 1561. Maximum Number of Coins You Can Get | [1561-maximum-number-of-coins-you-can-get.cpp](../MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp) | $O(n \log n)$ / $O(n)$ | Allocates an extra `deque` copy after sorting | [1561-maximum-number-of-coins-you-can-get.cpp](../optimized-solutions/MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp) | $O(n \log n)$ / $O(1)$ |
| 458. Poor Pigs | [0458-poor-pigs.cpp](../HARD/0458-poor-pigs.cpp) | $O(1)$ / $O(1)$ | Floating-point `log`/`ceil` precision sensitivity | [0458-poor-pigs.cpp](../optimized-solutions/HARD/0458-poor-pigs.cpp) | $O(\log B)$ / $O(1)$ |

## Detailed Notes

- **Two Sum (`0001`):** A single-pass hash map trades $O(n)$ space to drop time complexity from $O(n^2)$ to $O(n)$ and performs subtraction in `int64_t` (`long long`) to avoid signed overflow.
- **Search Insert Position (`0035`):** Binary search achieves the problem's $O(\log n)$ target instead of scanning linearly.
- **Jewels and Stones (`0771`):** Precomputing a 128-entry ASCII boolean table reduces $O(|J| \cdot |S|)$ scans to $O(|J| + |S|)$ with $O(1)$ fixed space.
- **Squares of a Sorted Array (`0977`):** Two pointers from both ends place the largest squared magnitude at the back in $O(n)$ time without sorting.
- **Unique Number of Occurrences (`1207`):** Hash map + hash set drops time from $O(n \log n)$ to $O(n)$ and keeps `arr` `const`.
- **Find the Distance Value (`1385`):** Sorting `arr2` once and running `bisect_left` checks `[a - d, a + d]` in $O(\log m)$ per element.
- **Number of Good Pairs (`1512`):** Counting prior occurrences in a single pass computes $\binom{c}{2}$ incrementally in $O(n)$ time.
- **Sort the People (`2418`):** Sorting indices instead of building a height-to-name `unordered_map` eliminates hashing, preserves inputs, and does not overwrite entries on duplicate heights.
- **Minimum Deletions to Make Array Sharp (`4083`):** Counting consecutive equal elements directly removes $O(n^2)$ `vector::erase` shifts and preserves the input vector.
- **Find the Mirror Exception (`4125`):** Prebuilding `set(nums)` changes membership queries from $O(n)$ to $O(1)$ average.
- **Single Number III (`0260`):** Bitwise XOR partitioning meets the $O(1)$ auxiliary space requirement; `unsigned int` avoids undefined negation on `INT_MIN`.
- **Maximum Number of Coins You Can Get (`1561`):** Striding directly over the sorted array from index `n / 3` by `2` avoids allocating a `std::deque`.
- **Poor Pigs (`0458`):** Exact integer multiplication avoids IEEE-754 logarithm rounding edge cases on exact powers like $4^p$.
