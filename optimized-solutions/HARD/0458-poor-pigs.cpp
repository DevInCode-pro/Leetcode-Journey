// Optimized Alternative — NOT submitted/verified on LeetCode.
// Original Accepted Submission: HARD/0458-poor-pigs.cpp (floating-point log/ceil)
//
// Approach: Exact integer power iteration counting how many pigs are needed so
// (states)^pigs >= buckets without floating-point rounding ambiguity.
// Time Complexity: O(log(buckets))
// Space Complexity: O(1)
// Why it is better: Eliminates IEEE-754 floating-point precision risk on exact powers.

class Solution {
public:
    int poorPigs(int buckets, int minutesToDie, int minutesToTest) {
        long long states = static_cast<long long>(minutesToTest / minutesToDie) + 1;
        long long capacity = 1;
        int pigs = 0;
        while (capacity < buckets) {
            capacity *= states;
            pigs++;
        }
        return pigs;
    }
};
