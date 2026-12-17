// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/0771-jewels-and-stones.cpp (O(|J| * |S|) time, O(1) space)
//
// Approach: Direct ASCII lookup table for jewel characters.
// Time Complexity: O(|J| + |S|)
// Space Complexity: O(1) (fixed 128-byte table)
// Why it is better: Avoids rescanning stones for every jewel character.

#include <array>
#include <string>

class Solution {
public:
    int numJewelsInStones(const std::string& jewels, const std::string& stones) {
        std::array<bool, 128> is_jewel{};
        for (unsigned char ch : jewels) {
            if (ch < is_jewel.size()) {
                is_jewel[ch] = true;
            }
        }
        int total = 0;
        for (unsigned char ch : stones) {
            if (ch < is_jewel.size() && is_jewel[ch]) {
                total++;
            }
        }
        return total;
    }
};
