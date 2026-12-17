class Solution {
public:
    int findNumbers(vector<int>& nums) {
        int i,count = 0;
        int n = nums.size();
        for (i =0; i < n; i++){
            if (to_string(nums[i]).size() % 2==0){
                count+=1;
            }

        }return count;
        
    }
};