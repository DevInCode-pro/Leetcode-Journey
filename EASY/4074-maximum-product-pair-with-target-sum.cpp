class Solution {
public:
    vector<int> maxProductPair(vector<int>& nums, int target) {
        int product,i,j;
        int ret_i= -1,ret_j=-1;
        long long int max_product= -238484723;
        for(i=0;i<=nums.size()-1;++i){
            for(j=0;j<=nums.size()-1;++j){
                if (nums[i]+nums[j]==target && nums[i]>nums[j] && i!=j){
                    product=nums[i]*nums[j];
                    if (max_product < product){
                        max_product = product;
                        ret_i=i;
                        ret_j=j;
                    }
                } 
            }
        }
        return {ret_i,ret_j};
    }
        
};