class Solution {
public:
    int minMergedInteger(vector<int>& nums) {
        int min_value = INT_MAX;
        for(size_t i=0; i<nums.size();i+=2){
            int first = nums[i];
            int second = nums[i+1];

            int temp = second;
            int mul = 1;

            while(temp>0){
                mul*=10;
                temp/=10;
            }
            int merged_value = (first*mul)+second;
            if (merged_value<min_value){
                min_value = merged_value;
            }
        }
        return min_value;
        
    }
};