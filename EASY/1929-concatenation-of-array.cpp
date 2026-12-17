class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        int i, n = nums.size();
        nums.resize(n*2);
        for (i = 0; i < n; i++){
            nums[i+n] = nums[i];}
        
        return nums;}
};