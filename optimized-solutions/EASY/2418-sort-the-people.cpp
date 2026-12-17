// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/2418-sort-the-people.cpp (O(n log n) time, O(n) space, mutates inputs)
//
// Approach: Sort an index permutation in descending height order and build output.
// Time Complexity: O(n log n)
// Space Complexity: O(n)
// Why it is better: Avoids hash map overhead, avoids mutating inputs, and handles duplicate heights safely.

#include <algorithm>
#include <numeric>
#include <string>
#include <vector>

class Solution {
public:
    std::vector<std::string> sortPeople(const std::vector<std::string>& names,
                                        const std::vector<int>& heights) {
        size_t n = names.size();
        std::vector<size_t> order(n);
        std::iota(order.begin(), order.end(), 0);
        std::sort(order.begin(), order.end(),
                  [&](size_t a, size_t b) { return heights[a] > heights[b]; });
        std::vector<std::string> res;
        res.reserve(n);
        for (size_t idx : order) {
            res.push_back(names[idx]);
        }
        return res;
    }
};
