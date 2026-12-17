class Solution {
public:
    vector<int> maxProductPair(vector<int>& nums, int target) {
        int ret_i = -1;
        int ret_j = -1;
        long long max_product = LLONG_MIN;
        bool found = false;
        for (size_t i = 0; i < nums.size(); ++i) {
            for (size_t j = 0; j < nums.size(); ++j) {
                if (static_cast<long long>(nums[i]) + nums[j] == target &&
                    nums[i] > nums[j] && i != j) {
                    long long product = static_cast<long long>(nums[i]) * nums[j];
                    if (!found || max_product < product) {
                        max_product = product;
                        ret_i = static_cast<int>(i);
                        ret_j = static_cast<int>(j);
                        found = true;
                    }
                }
            }
        }
        return {ret_i, ret_j};
    }
};
