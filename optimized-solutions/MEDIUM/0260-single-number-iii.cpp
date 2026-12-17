// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: MEDIUM/0260-single-number-iii.cpp (O(n) time, O(n) space)
//
// Approach: XOR all values to obtain a ^ b, isolate the lowest set bit safely via unsigned
// arithmetic (avoiding UB when diff == INT_MIN), and partition elements into two buckets.
// Time Complexity: O(n)
// Space Complexity: O(1)
// Why it is better: Achieves constant auxiliary space instead of O(n) hash map storage.

#include <vector>

class Solution {
public:
    std::vector<int> singleNumber(const std::vector<int>& nums) {
        unsigned int diff = 0;
        for (int x : nums) {
            diff ^= static_cast<unsigned int>(x);
        }
        unsigned int lowest_bit = diff & (~diff + 1U);
        int a = 0;
        int b = 0;
        for (int x : nums) {
            if (static_cast<unsigned int>(x) & lowest_bit) {
                a ^= x;
            } else {
                b ^= x;
            }
        }
        return {a, b};
    }
};
