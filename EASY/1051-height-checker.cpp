class Solution {
public:
    int heightChecker(vector<int>& heights) {
        vector<int> expected = heights;
        int count = 0;
        sort(expected.begin(), expected.end());
        for (size_t i = 0; i < heights.size(); ++i) {
            if (heights[i] != expected[i]) {
                count += 1;
            }
        }
        return count;
    }
};
