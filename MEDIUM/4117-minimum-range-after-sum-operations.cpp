class Solution {
public:
    int minRange(int a, int b, int c) {
        vector<int>nums={a,b,c};
        sort(nums.begin(),nums.end());
        int initial_range=nums[2]-nums[0];
       
        nums[2]=nums[0]+nums[1];
        sort(nums.begin(),nums.end());
        int new_range=nums[2]-nums[0];
        return min(initial_range,new_range);
        
            
        
    }
};