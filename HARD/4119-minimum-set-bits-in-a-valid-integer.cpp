class Solution {
public:
    int minSetBits(vector<int>& nums, int k) {
        int n=nums.size();
        int max_b=17;
        int limit= 1 << max_b;
        int full = limit-1;
        vector<int>bit_count(max_b,0);
        vector<bool>sub(limit,false);
        for (int i=0;i<n;i++){
            for (int b=0;b<max_b;b++){
                if((nums[i]>>b)&1){
                    bit_count[b]++;
                }
            }
        
        if(i>=k)
            for(int b=0;b<max_b;b++){
                if((nums[i-k]>>b)&1){
                    bit_count[b]--;
                    
                }
            }
        
        if(i>=k-1){
            int x=0;
            for(int b=0;b<max_b;b++){
                if(bit_count[b]==k){
                    x|=(1<<b);
                }
            }
            if(x==0)return -1;
            sub[x]=true;
        }
        }
        
    
        for (int b=0; b<max_b;b++){
            for (int mask=0;mask<limit;mask++){
                if(mask & (1<<b)){
                    if(sub[mask^(1<<b)]){
                        sub[mask]=true;
                }
            }
        }
        
    }
    int ans=max_b;
    for(int y=1;y<limit;y++){
        int comp=full^y;
        if(!sub[comp]){
            ans=min(ans,__builtin_popcount(y));
        }
    }
    return ans;
    }
};