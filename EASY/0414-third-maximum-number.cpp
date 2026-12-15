class Solution {
public:
    int thirdMax(vector<int>& nums) {
        int i, n = nums.size();
        long long  first_max = -3e10;
        for (i = 0; i < n; i++){
            if (nums[i]>first_max){
            first_max = nums[i];
            }
        } 
        long int second_max = -3e10;
        for (i = 0; i < n; i++){
            if (nums[i] > second_max && nums[i] < first_max){
                second_max = nums[i];

            }
        }
        long int third_max = -3e10;
        for (i = 0; i < n; i++){
            if (nums[i] > third_max && nums[i] < second_max){
                third_max = nums[i];
            }
        }
        if (third_max == -3e10){
            return first_max;
        }

        return third_max;
    }
};