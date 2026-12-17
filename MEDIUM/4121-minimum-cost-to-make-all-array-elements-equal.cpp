class Solution {
public:
    long long minCost(vector<int>& nums) {
        int n=nums.size();
        bool all_equal=true;
        for(int i=1;i<n;i++){
            if (nums[i]!=nums[0]){
                all_equal=false;
                break;
            }
        }
        if (all_equal) return 0;
        long long ans=-1;
        for(int i=1;i<n-1;i++){
            int l=i;
            while(l>0 &&nums[l-1]==nums[i]){
                l--;
            }
            int r=i;
            while(r<n-1 && nums[r+1]==nums[i]){
                r++;
            }
            long long current_cost=0;
            if(l>0){
                current_cost+=1LL*l*nums[i];
            }
            if(r<n-1){
                current_cost+=(1LL*(n-1-r)*nums[i]);
            }
            if(ans== -1 || current_cost<ans){
                ans=current_cost;
            }
            i=r;
        }
        
        
        return ans;
        
        
    }
};