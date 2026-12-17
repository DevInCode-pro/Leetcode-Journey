class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums, long long k) {
        sort(nums.begin(), nums.end());
        long long sum = 0;
        for (size_t i = 0; i < nums.size(); ++i) {
            if (sum + nums[i] == k) {
                if (i + 1 == nums.size()) {
                    return {};
                }
                if (nums[i] != nums.back()) {
                    swap(nums[i], nums.back());
                } else if (nums[0] != nums.back()) {
                    swap(nums[0], nums.back());
                } else {
                    return {};
                }
                break;
            }
            sum += nums[i];
        }
        return nums;
    }
};
