class Solution {
public:
    double extremumRatioSum(vector<int>& nums) {
        
        double ans = 0;
        auto solve = [&](auto& self, int l, int r) -> void {
            if (l == r) {
                ans += 1.0;
                return;
            }
            int mid = (l + r) / 2;
            self(self, l, mid);
            self(self, mid + 1, r);
            int len = r - mid;
            vector<int> rmx(len), rmn(len);
            vector<double> psum(len + 1, 0), pinv(len + 1, 0), prat(len + 1, 0);
            for (int j = 0; j < len; j++) {
                int val = nums[mid + 1 + j];
                rmx[j] = (j == 0) ? val : max(rmx[j - 1], val);
                rmn[j] = (j == 0) ? val : min(rmn[j - 1], val);
                psum[j + 1] = psum[j] + rmx[j];
                pinv[j + 1] = pinv[j] + 1.0 / rmn[j];
                prat[j + 1] = prat[j] + (double)rmx[j] / rmn[j];
            }
            int lmx = 0, lmn = 1e9, p1 = 0, p2 = 0;
            for (int i = mid; i >= l; i--) {
                lmx = max(lmx, nums[i]);
                lmn = min(lmn, nums[i]);
                while (p1 < len && rmx[p1] <= lmx) p1++;
                while (p2 < len && rmn[p2] >= lmn) p2++;
                int x = min(p1, p2);
                int y = max(p1, p2);
                ans += 1.0 * x * lmx / lmn;
                if (p1 < p2) {
                    ans += (psum[y] - psum[x]) / lmn;
                } else {
                    ans += lmx * (pinv[y] - pinv[x]);
                }
                ans += prat[len] - prat[y];
            }
        };
        solve(solve, 0, nums.size() - 1);
        return ans;
    
        
        
    }
};
