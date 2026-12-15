class Solution {
public:
    int longestMirrorSubsequence(vector<int>& nums) {
        int n=nums.size(),ans=1;
        vector<bitset<1005>>L(26);
        L[0][500]=1;
        auto update=[&](vector<bitset<1005>>& dp,int x){
            for(int k=25; k>=1; k--){
                dp[k] |= x>=0 ? dp[k-1] << x: dp[k-1] >> -x;
            }
            
        };
        for(int split=1; split<n;split++){
            update(L,nums[split-1]);
            for(int odd=0; odd<=1;odd++){
                vector<bitset<1005>>R(26);
                R[0][500]=1;
                for(int i=split+odd; i<n;i++) update(R,nums[i]);
                for(int k=1; k<=25;k++){
                    if((L[k]&R[k]).any()) ans=max(ans,2*k+odd);
                }
                
                   
            }
        }
        return ans;
        
    }
};