class Solution {
public:
    int minOperations(vector<int>& nums) {
        int n=nums.size();
        if (n<3)return -1;
        int max_v=2000;
        long long ifn =1e15;
        vector <vector<long long>>left_dp(n,vector<long long>(max_v+1,ifn));
        for(int v=1; v<= max_v;v++){
            left_dp[0][v]=abs(nums[0]-v);
        }
        for (int i=1;i<n;i++){
            long long min_prev=ifn;
            for (int v=2; v<=max_v;v++){
                min_prev=min(min_prev,left_dp[i-1][v-1]);
                if (min_prev , ifn){
                    left_dp[i][v]=min_prev+abs(nums[i]-v);
                        
                }
            }
        }
        vector<vector<long long>>right_dp(n,vector<long long>(max_v+1,ifn));
        for (int v=1; v<=max_v;v++){
            right_dp[n-1][v]=abs(nums[n-1]-v);
    
        }
        for (int i=n-2;i>=0; i--){
            long long min_next=ifn;
            for (int v=2; v<=max_v;v++){
                min_next=min(min_next,right_dp[i+1][v-1]);
                if (min_next < ifn){
                    right_dp[i][v]=min_next+abs(nums[i]-v);
                }
                    
        }
}
        long long ans=ifn;
        for (int peak=1;peak<=n-2;peak++){
            for (int v=1;v<=max_v;v++){
                if (left_dp[peak][v]< ifn && right_dp[peak][v]<ifn){
                    long long cost= left_dp[peak][v]+right_dp[peak][v]-abs(nums[peak]-v);
                    ans=min(ans,cost);
                }
            }
        }
        return (ans==ifn) ? -1 : (int)ans;
    }
};
