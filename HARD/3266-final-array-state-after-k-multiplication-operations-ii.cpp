class Solution {
public:
    vector<int> getFinalState(vector<int>& nums, int k, int multiplier) {
        if (multiplier==1) return nums;
        const long long  MOD =1e9+7;
        int n=nums.size(),mx=*max_element(nums.begin(),nums.end());
        priority_queue<pair<long long,int>,vector<pair<long long,int>>,greater<>> pq;
        for (int i=0;i<n; i++) pq.push({nums[i],i});
        while(k && pq.top().first<mx){
            auto[v,i]=pq.top();
            pq.pop();
            pq.push({v*multiplier,i});
            k--;
        }
        auto power=[&](long long b,long long e){
            long long r=1;
            for (;e;e>>=1,b=b*b%MOD)
                if(e&1)r=r*b%MOD;
            return r;

            
            };
            long long p0=power(multiplier,k/n),p1=p0*multiplier % MOD;
            int rem = k % n;
            while (!pq.empty()) {
            auto [v, i] = pq.top();
            pq.pop();
            nums[i] = (v % MOD) * (rem-- > 0 ? p1 : p0) % MOD;
        }
        return nums;
        
    }
};