class Solution {
public:
    long long countSubarrays(vector<int>& nums) {
        
        int n = nums.size();
        long long ans = 0;
        vector<array<int, 3>> segs;
        for (int r = 0; r < n; ++r) {
            vector<array<int, 3>> nsegs;
            segs.push_back({nums[r], nums[r], r});
            for (auto& s : segs) {
                int na = s[0] & nums[r];
                int ng = gcd(s[1], nums[r]);
                if (!nsegs.empty() && nsegs.back()[0] == na && nsegs.back()[1] == ng) {
                    continue;
                }
                nsegs.push_back({na, ng, s[2]});
            }
            segs = move(nsegs);
            for (int i = 0; i < (int)segs.size(); ++i) {
                if (segs[i][0] == segs[i][1]) {
                    int L = segs[i][2];
                    int R = (i + 1 < (int)segs.size()) ? segs[i + 1][2] - 1 : r;
                    ans += (R - L + 1);
                }
            }
        }
        return ans;
    
    }
};
