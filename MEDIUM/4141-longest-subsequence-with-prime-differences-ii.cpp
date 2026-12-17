class Solution {
public:
    int longestGoodSubsequence(vector<int>& nums) {
        static bitset<10000005>np;
        if(!np[0]){
            np[0]=np[1]=1;
            for (int i=2;i*i<=10000000;i++)
                if(!np[i])
                   for(int j=i*i;j<=10000000;j+=i)np[j]=1;
        }
        int n=nums.size();
        vector<int>dp(n,1);
        for(int i=0;i<n;i++)
           for(int j=0;j<i;j++)
              if(!np[abs(nums[i]-nums[j])])
                 dp[i]=max(dp[i],dp[j]+1);
        return *max_element(dp.begin(),dp.end());
        }
};
