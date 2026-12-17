// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/0977-squares-of-a-sorted-array.cpp (O(n log n) time, O(log n) space)
//
// Approach: Two pointers starting from both ends, writing largest squares from back to front.
// Time Complexity: O(n)
// Space Complexity: O(n) for output (O(1) auxiliary beyond output)
// Why it is better: Eliminates O(n log n) sorting by exploiting monotonic magnitudes at the ends.

#include <cstdlib>
#include <vector>

class Solution {
public:
    std::vector<int> sortedSquares(const std::vector<int>& nums) {
        int n = static_cast<int>(nums.size());
        std::vector<int> res(n);
        int left = 0;
        int right = n - 1;
        for (int idx = n - 1; idx >= 0; --idx) {
            if (std::abs(nums[left]) >= std::abs(nums[right])) {
                res[idx] = nums[left] * nums[left];
                left++;
            } else {
                res[idx] = nums[right] * nums[right];
                right--;
            }
        }
        return res;
    }
};
