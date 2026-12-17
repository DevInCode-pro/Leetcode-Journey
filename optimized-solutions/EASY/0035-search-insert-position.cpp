// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/0035-search-insert-position.cpp (O(n) time, O(1) space)
//
// Approach: Lower-bound binary search over the sorted array.
// Time Complexity: O(log n)
// Space Complexity: O(1)
// Why it is better: Exploits sorted order to achieve logarithmic runtime.

#include <vector>

class Solution {
public:
    int searchInsert(const std::vector<int>& nums, int target) {
        int lo = 0;
        int hi = static_cast<int>(nums.size());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;
    }
};
