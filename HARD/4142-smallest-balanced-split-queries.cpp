class Solution {
public:
    vector<int> balancedSplits(string s, vector<string>& queries) {
        int fst[26];
        int lst[26];
        memset(fst, -1, sizeof(fst));
        for (size_t i = 0; i < s.size(); ++i) {
            int c = s[i] - 'a';
            if (fst[c] == -1) {
                fst[c] = static_cast<int>(i);
            }
            lst[c] = static_cast<int>(i);
        }
        vector<int> ans;
        ans.reserve(queries.size());
        for (const auto& q : queries) {
            vector<int> ev;
            for (int c = q[0] - 'a'; c <= q[1] - 'a'; ++c) {
                if (fst[c] != -1) {
                    ev.push_back(fst[c]);
                    ev.push_back(lst[c]);
                }
            }
            int k = static_cast<int>(ev.size()) / 2;
            if (k == 0) {
                ans.push_back(0);
                continue;
            }
            sort(ev.begin(), ev.end());
            ans.push_back(ev[k - 1] < ev[k] ? ev[k - 1] : -1);
        }
        return ans;
    }
};
