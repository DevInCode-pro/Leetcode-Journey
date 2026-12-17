# Original Solution Preservation Record

In accordance with the repository's **Exact Submission Preservation Policy**, **zero characters were modified** across all **166** original accepted LeetCode submissions under `EASY/`, `MEDIUM/`, and `HARD/`.

- Every file under `EASY/`, `MEDIUM/`, and `HARD/` is byte-for-byte identical to the accepted submission retrieved from LeetCode (`THARUN_DEV_666`).
- No non-submitted or alternative solution files are included in this repository.
- Validation and unit tests run against the unmodified files using external C++20/Python runtime preludes ([`tests/cpp_preamble.hpp`](../tests/cpp_preamble.hpp) and [`tests/test_repository.py`](../tests/test_repository.py)) without altering any solution file.

## Observed Notes on Unmodified Submissions

During read-only engineering inspection, the following characteristics were documented for future reference (while keeping every file untouched):

- **C++20 feature usage:** `MEDIUM/2295-replace-elements-in-an-array.cpp` uses `std::views::reverse` (compiled with `-std=c++20` in CI).
- **Platform integer width:** `EASY/0414-third-maximum-number.cpp` uses `long int` for `-3e10` (safe on LeetCode's 64-bit Linux LP64 judge; overflows 32-bit `long` on Windows LLP64).
- **Python 2 submission syntax:** `MEDIUM/0047-permutations-ii.py` uses Python 2 `xrange` (mapped to `range` in the test harness).
- **Implicit LeetCode judge imports:** 29 `.py` files rely on LeetCode's built-in runtime prelude (`List`, `deque`, `defaultdict`, `cache`, `reduce`, `batched`, `pairwise`, `repeat`, `gcd`, `lcm`, `inf`, `nan`, `bisect_left`, `heapify`, `heappop`, `nlargest`, `nsmallest`, `concat`, `ascii_lowercase`, `math`, `heapq`).
- **Minor edge-case / code-hygiene observations:** `EASY/0888` uses `/` instead of `//`, `EASY/2894` has an unused `i += 1` inside a `for` loop, `MEDIUM/0921` has a duplicate `return` line, `MEDIUM/1190` aliases `stk = res = []`, `MEDIUM/4084` has an unused outer declaration, and `MEDIUM/4118` contains a comma-operator typo (`if (min_prev , ifn)`).
