class Solution {
public:
    int minDeletions(vector<int>& nums) {
        int a = 0;
        int i;
        for (i =1;i<nums.size();++i){
            if ((nums[i-1]^nums[i])==0){
                nums.erase(nums.begin()+i);
                a++;
                i--;
                    
            }
            }
        return a;
        }
};