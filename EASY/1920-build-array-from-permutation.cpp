class Solution {
public:
    vector<int> buildArray(vector<int>& nums) {
        int i;
        vector<int> ans(nums.size());
        for ( i = 0; i < nums.size();i++){
            ans[i] = nums[nums[i]];

        }
        return ans;
        
    }
};