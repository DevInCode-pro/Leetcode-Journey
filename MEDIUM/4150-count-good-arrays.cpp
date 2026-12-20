class Solution {
public:
    int countGoodArrays(vector<int>& nums) {
        int mod=1e9+7;
        vector<long long>dp(105,0);
        for(int v=1;v<=nums[0];v++){
            dp[v]=1;
        }
        for(int i=1; i<nums.size();i++){
            vector<long long>ndp(105,0);
            for(int v=1;v<=nums[i];v++){
                ndp[v]=(dp[v-1]+dp[v]+dp[v+1])%mod;
            }
            dp=ndp;
        }
        long long ans=0;
        for(int v=1;v<=nums.back();v++){
            ans=(ans+dp[v])%mod;
        }
        return ans;
    }
};
