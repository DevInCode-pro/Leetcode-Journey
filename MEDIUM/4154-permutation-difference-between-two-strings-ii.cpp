class Solution {
public:
    long long findPermutationDifference(string s, string t) {
        
        int n = s.size();
        vector<int> pos[26];
        for (int i = 0; i < n; ++i) {
            pos[s[i] - 'a'].push_back(i);
        }
        int ptr[26] = {0};
        long long ans = 0;
        for (int j = 0; j < n; ++j) {
            int c = t[j] - 'a';
            ans += abs(pos[c][ptr[c]++] - j);
        }
        return ans;
    
    }
};
