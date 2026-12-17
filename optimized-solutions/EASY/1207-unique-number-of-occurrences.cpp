// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: EASY/1207-unique-number-of-occurrences.cpp (O(n log n) time, O(n) space)
//
// Approach: Hash map for element frequencies + hash set to verify uniqueness of frequencies.
// Time Complexity: O(n) average
// Space Complexity: O(n)
// Why it is better: Removes both sorting passes while preserving input without mutation.

#include <unordered_map>
#include <unordered_set>
#include <vector>

class Solution {
public:
    bool uniqueOccurrences(const std::vector<int>& arr) {
        std::unordered_map<int, int> freq;
        freq.reserve(arr.size());
        for (int x : arr) {
            ++freq[x];
        }
        std::unordered_set<int> seen;
        seen.reserve(freq.size());
        for (const auto& [val, count] : freq) {
            (void)val;
            if (!seen.insert(count).second) {
                return false;
            }
        }
        return true;
    }
};
