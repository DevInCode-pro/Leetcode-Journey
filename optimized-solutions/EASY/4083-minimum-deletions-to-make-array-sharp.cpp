// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/4083-minimum-deletions-to-make-array-sharp.cpp (O(n^2) via erase)
//
// Approach: Single pass counting adjacent duplicates without erasing or mutating nums.
// Time Complexity: O(n)
// Space Complexity: O(1)
// Why it is better: Eliminates O(n) shifts inside vector::erase per duplicate element.

#include <vector>

class Solution {
public:
    int minDeletions(const std::vector<int>& nums) {
        int deletions = 0;
        for (size_t i = 1; i < nums.size(); ++i) {
            if (nums[i] == nums[i - 1]) {
                deletions++;
            }
        }
        return deletions;
    }
};
