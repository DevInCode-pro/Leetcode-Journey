class Solution {
public:
    vector<bool> friendRequests(int n, vector<vector<int>>& restrictions, vector<vector<int>>& requests) {
        vector<int> parent(n);
        vector<int> sz(n, 1);
        for (int i = 0; i < n; ++i) {
            parent[i] = i;
        }

        auto find = [&](int x) {
            while (parent[x] != x) {
                parent[x] = parent[parent[x]];
                x = parent[x];
            }
            return x;
        };

        vector<bool> result;
        result.reserve(requests.size());

        for (const auto& req : requests) {
            int ru = find(req[0]);
            int rv = find(req[1]);

            if (ru == rv) {
                result.push_back(true);
                continue;
            }

            bool ok = true;
            for (const auto& res : restrictions) {
                int rx = find(res[0]);
                int ry = find(res[1]);
                if ((rx == ru && ry == rv) || (rx == rv && ry == ru)) {
                    ok = false;
                    break;
                }
            }

            if (ok) {
                if (sz[ru] < sz[rv]) {
                    swap(ru, rv);
                }
                parent[rv] = ru;
                sz[ru] += sz[rv];
                result.push_back(true);
            } else {
                result.push_back(false);
            }
        }

        return result;
    }
};
