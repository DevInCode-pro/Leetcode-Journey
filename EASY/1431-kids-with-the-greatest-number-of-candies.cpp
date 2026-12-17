class Solution {
public:
    vector<bool> kidsWithCandies(vector<int>& candies, int extraCandies) {
        size_t n = candies.size();
        vector<bool> result(n);
        int max_val = candies[0];
        for (size_t i = 0; i < n; ++i) {
            if (candies[i] > max_val) {
                max_val = candies[i];
            }
        }
        for (size_t i = 0; i < n; ++i) {
            candies[i] += extraCandies;
            result[i] = candies[i] >= max_val;
        }
        return result;
    }
};
