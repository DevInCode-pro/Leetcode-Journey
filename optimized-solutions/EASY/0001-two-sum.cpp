// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/0001-two-sum.cpp (O(n^2) time, O(1) space)
//
// Approach: Single-pass hash map storing each seen value's index.
// Time Complexity: O(n) average
// Space Complexity: O(n)
// Why it is better: Replaces quadratic pairwise scanning with O(1) complement lookup
// and uses long long arithmetic when computing the complement to prevent overflow.

#include <unordered_map>
#include <vector>

class Solution {
public:
    std::vector<int> twoSum(const std::vector<int>& nums, int target) {
        std::unordered_map<long long, int> seen;
        seen.reserve(nums.size());
        for (size_t i = 0; i < nums.size(); ++i) {
            long long need = static_cast<long long>(target) - nums[i];
            auto it = seen.find(need);
            if (it != seen.end()) {
                return {it->second, static_cast<int>(i)};
            }
            seen[nums[i]] = static_cast<int>(i);
        }
        return {};
    }
};
