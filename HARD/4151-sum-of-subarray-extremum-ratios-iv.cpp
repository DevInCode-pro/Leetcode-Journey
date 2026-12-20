class Solution {
public:
    long long extremumRatioSum(vector<int>& nums) {

        int n = nums.size();
        vector<int> L(n, -1), R(n, n), stk;
        for (int i = 0; i < n; i++) {
            while (!stk.empty() && nums[stk.back()] > nums[i])
                stk.pop_back();
            if (!stk.empty())
                L[i] = stk.back();
            stk.push_back(i);
        }
        stk.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!stk.empty() && nums[stk.back()] > nums[i])
                stk.pop_back();
            if (!stk.empty())
                R[i] = stk.back();
            stk.push_back(i);
        }
        int K = 18;
        vector<vector<int>> st(K, vector<int>(n));
        st[0] = nums;
        for (int j = 1; j < K; j++) {
            for (int i = 0; i + (1 << j) <= n; i++) {
                st[j][i] = max(st[j - 1][i], st[j - 1][i + (1 << (j - 1))]);
            }
        }
        auto getMax = [&](int l, int r) {
            int j = __lg(r - l + 1);
            return max(st[j][l], st[j][r - (1 << j) + 1]);
        };
        long long ans = 0;
        for (int i = 0; i < n; i++) {
            int mn = nums[i];
            ans+=1;
            int curL = i-1;
            int curR = i+1;
            while (curL > L[i] || curR < R[i]) {
                int qL = (curL > L[i]) ? getMax(curL, i) / mn : 1e9;
                int qR = (curR < R[i]) ? getMax(i, curR) / mn : 1e9;
                int q = min(qL, qR);
                long long target = 1LL * (q + 1) * mn;
                if (qL <= qR) {
                    int lo = L[i] + 1, hi = curL, nxtL = curL;
                    while (lo <= hi) {
                        int mid = (lo + hi) / 2;
                        if (getMax(mid, i) < target) {
                            nxtL = mid;
                            hi = mid - 1;
                        } else {
                            lo = mid + 1;
                        }
                    }
                    ans += 1LL * q * (curL - nxtL + 1) * (curR - i);
                    curL = nxtL - 1;
                } else {
                    int lo = curR, hi = R[i] - 1, nxtR = curR;
                    while (lo <= hi) {
                        int mid = (lo + hi) / 2;
                        if (getMax(i, mid) < target) {
                            nxtR = mid;
                            lo = mid + 1;
                        } else {
                            hi = mid - 1;
                        }
                    }
                    ans += 1LL * q * (nxtR - curR + 1) * (i - curL);
                    curR = nxtR + 1;
                }
            }
        }
    
    return ans;
    }
};
