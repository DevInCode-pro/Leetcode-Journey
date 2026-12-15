class Solution {
public:
    vector<int> pivotArray(vector<int>& nums, int pivot) {
        int left = 0,right = nums.size()-1;
        vector<int>result(nums.size());
        for(int i = 0; i < nums.size();i++){
            if (nums[i] < pivot){
                result[left] = nums[i];
                left+=1;
                }
        }
            for (int i =nums.size()-1;i>=0;i--){
            if (nums[i] > pivot){
            result[right]=nums[i];
            right-=1;
                }  
            }    
         while(left <= right){
            result[left] = pivot;
            left++;
        }
        return result;
         
    }   
};