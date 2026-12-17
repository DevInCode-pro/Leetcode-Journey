// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: MEDIUM/1561-maximum-number-of-coins-you-can-get.cpp
// (O(n log n) time, O(n) extra deque space)
//
// Approach: Sort piles and sum every second largest element starting from index n / 3.
// Time Complexity: O(n log n)
// Space Complexity: O(1) auxiliary (in-place sort)
// Why it is better: Eliminates the O(n) deque copy while computing the exact same greedy picks.

#include <algorithm>
#include <vector>

class Solution {
public:
    int maxCoins(std::vector<int>& piles) {
        std::sort(piles.begin(), piles.end());
        int ans = 0;
        for (size_t i = piles.size() / 3; i < piles.size(); i += 2) {
            ans += piles[i];
        }
        return ans;
    }
};
