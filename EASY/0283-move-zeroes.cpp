class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int left = 0;
        for (size_t right = 0; right < nums.size(); ++right) {
            if (nums[right] != 0) {
                swap(nums[right], nums[left]);
                left++;
            }
        }
    }
};
