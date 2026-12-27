class Solution {
public:
    vector<long long> countSubarrays(vector<int>& nums, vector<vector<int>>& queries) {
        
        int n = nums.size();
        int q = queries.size();
        vector<long long> ans(q);
        vector<vector<pair<int, int>>> qs(n);
        for (int i = 0; i < q; ++i) {
            qs[queries[i][1]].push_back({queries[i][0], i});
        }

        vector<long long> tr(4 * n + 4, 0), lz(4 * n + 4, 0);

        auto push = [&](int u, int l, int r) {
            if (lz[u] != 0) {
                int m = (l + r) / 2;
                tr[2 * u] += lz[u] * (m - l + 1);
                lz[2 * u] += lz[u];
                tr[2 * u + 1] += lz[u] * (r - m);
                lz[2 * u + 1] += lz[u];
                lz[u] = 0;
            }
        };

        auto upd = [&](auto& self, int u, int l, int r, int ql, int qr) -> void {
            if (ql <= l && r <= qr) {
                tr[u] += (r - l + 1);
                lz[u] += 1;
                return;
            }
            push(u, l, r);
            int m = (l + r) / 2;
            if (ql <= m) self(self, 2 * u, l, m, ql, qr);
            if (qr > m) self(self, 2 * u + 1, m + 1, r, ql, qr);
            tr[u] = tr[2 * u] + tr[2 * u + 1];
        };

        auto qry = [&](auto& self, int u, int l, int r, int ql, int qr) -> long long {
            if (ql <= l && r <= qr) {
                return tr[u];
            }
            push(u, l, r);
            int m = (l + r) / 2;
            long long res = 0;
            if (ql <= m) res += self(self, 2 * u, l, m, ql, qr);
            if (qr > m) res += self(self, 2 * u + 1, m + 1, r, ql, qr);
            return res;
        };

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
                    upd(upd, 1, 0, n - 1, L, R);
                }
            }
            for (auto& p : qs[r]) {
                int l = p.first, idx = p.second;
                ans[idx] = qry(qry, 1, 0, n - 1, l, r);
            }
        }
        return ans;
   
        
    }
};
