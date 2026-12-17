// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/1512-number-of-good-pairs.cpp (O(n^2) time, O(1) space)
//
// Approach: Single-pass frequency counter accumulating matching prior occurrences.
// Time Complexity: O(n) average
// Space Complexity: O(n)
// Why it is better: Reduces quadratic pair enumeration to linear time.

#include <unordered_map>
#include <vector>

class Solution {
public:
    int numIdenticalPairs(const std::vector<int>& nums) {
        std::unordered_map<int, int> freq;
        freq.reserve(nums.size());
        int pairs = 0;
        for (int x : nums) {
            pairs += freq[x]++;
        }
        return pairs;
    }
};
