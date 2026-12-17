class Solution {
public:
    int thirdMax(vector<int>& nums) {
        int n = static_cast<int>(nums.size());
        long long first_max = LLONG_MIN;
        for (int i = 0; i < n; ++i) {
            if (nums[i] > first_max) {
                first_max = nums[i];
            }
        }
        long long second_max = LLONG_MIN;
        for (int i = 0; i < n; ++i) {
            if (nums[i] > second_max && nums[i] < first_max) {
                second_max = nums[i];
            }
        }
        long long third_max = LLONG_MIN;
        for (int i = 0; i < n; ++i) {
            if (nums[i] > third_max && nums[i] < second_max) {
                third_max = nums[i];
            }
        }
        if (third_max == LLONG_MIN) {
            return static_cast<int>(first_max);
        }
        return static_cast<int>(third_max);
    }
};
