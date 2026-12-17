# Disclosed Modifications to Original Accepted Solutions

In accordance with the repository's **Original Solution Preservation Policy**, no original accepted algorithm was replaced. Every original raw submission remains recoverable from prior git history (`f5907c8`..`67137f7`).

The following surgical changes were applied solely for **formatting, standalone compatibility, C++17 conformance, and verified correctness/portability fixes**:

## 1. Repository-Wide Formatting Normalization
- Expanded hard tabs to 4 spaces (`MEDIUM/0260-single-number-iii.cpp`, `MEDIUM/2442-count-number-of-distinct-integers-after-reverse-operations.py`).
- Stripped trailing whitespace (146 files) and ensured a single trailing LF newline (159 files).
- Standardized indentation and brace placement across compressed or inconsistently formatted files (e.g., `EASY/1207`, `MEDIUM/0015`, `HARD/0068`, `HARD/4137`).

## 2. C++17 Compatibility & Compiler Warning / Portability Fixes
| File | Change | Reason |
| --- | --- | --- |
| `MEDIUM/2295-replace-elements-in-an-array.cpp` | Replaced C++20 `operations \| views::reverse` with reverse index loop; renamed `final` to `mapping`. | `views::reverse` fails under `-std=c++17`; `final` is a contextual keyword. |
| `EASY/0414-third-maximum-number.cpp` | Changed `long int` to `long long` and `-3e10` to `LLONG_MIN`. | `long int` is 32-bit on Windows (LLP64), overflowing `-3e10`. |
| `EASY/4074-maximum-product-pair-with-target-sum.cpp` | Used `size_t` loop indices, `long long` product, and `LLONG_MIN` + `found` flag. | Fixed `-Wsign-compare`, `nums.size() - 1` underflow risk, and magic sentinel `-238484723`. |
| `MEDIUM/0921-minimum-add-to-make-parentheses-valid.cpp` | Removed duplicate unreachable `return add + open;`. | Dead code cleanup. |
| `MEDIUM/2396-strictly-palindromic-number.cpp` | Commented unused parameter `int /* n */`. | Eliminated `-Wunused-parameter`. |
| `MEDIUM/4084-last-visited-cell-in-a-directional-grid.cpp` | Removed no-op `vector<int>{r, c};` and shadowed outer `next_r`, `next_c`. | Eliminated `-Wunused-variable` and dead statement. |
| `MEDIUM/4118-minimum-operations-to-make-mountain-array-i.cpp` | Fixed `if (min_prev , ifn)` to `if (min_prev < ifn)` and renamed `ifn` to `inf`. | Fixed comma-operator typo (`-Wunused-value`) where `min_prev` was ignored. |
| 21 additional `.cpp` files | Updated `int` vs `.size()`/`.length()` loop comparisons to `size_t` or `static_cast<int>`. | Eliminated all `-Wsign-compare` warnings under `-Wall -Wextra -Werror`. |

## 3. Python 3 Standalone Compatibility & Latent Fix Disclosures
| File | Change | Reason |
| --- | --- | --- |
| `MEDIUM/0047-permutations-ii.py` | Replaced Python 2 `xrange` with `range`, `Solution(object)` with `Solution`, added `from functools import reduce`. | `xrange` fails with `NameError` in Python 3. |
| `EASY/0888-fair-candy-swap.py` | Changed `/ 2` to `// 2`. | Float division in Python 3 returned `[float, int]` instead of `[int, int]`. |
| `EASY/2894-divisible-and-non-divisible-sums-difference.py` | Removed dead `i += 1` inside `for i in range(...)`. | Misleading no-op statement. |
| `MEDIUM/1190-reverse-substrings-between-each-pair-of-parentheses.py` | Split `stk = res = []` into `stk = []` and `res = []`. | Eliminated dangerous shared-list aliasing. |
| 29 `.py` files | Added explicit standard-library / `typing` imports (`List`, `deque`, `defaultdict`, `cache`, `reduce`, `batched`, `pairwise`, `repeat`, `gcd`, `lcm`, `inf`, `nan`, `bisect_left`, `heapify`, `heappop`, `nlargest`, `nsmallest`, `concat`, `ascii_lowercase`, `math`, `heapq`). | LeetCode injects these implicitly; explicit imports allow standalone execution and linting. |
