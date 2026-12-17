class Solution {
public:
    int numIdenticalPairs(vector<int>& nums) {
        int i,j;
        int count = 0;
        for(i = 0; i < nums.size();i++){
            for (j = 1; j < nums.size(); j++){
                if (nums[i]==nums[j] && i < j){
                    count = count + 1;
                }
            }
        }
        return count;
        
    }
};