class Solution {
public:
    long long maxScore(vector<vector<int>>& events,
                       vector<vector<int>>& transitionCost,
                       vector<int>& decay) {

        int n = events.size();
        long long inf = 1e18;
        vector<vector<vector<long long>>> dp(
            n, vector<vector<long long>>(3, vector<long long>(n + 1, -inf)));
        for (int s = 0; s < 3; s++) {
            dp[0][s][0] = events[0][s];
        }
        for (int i = 1; i < n; i++) {
            for (int cur = 0; cur < 3; cur++) {
                for (int prev = 0; prev < 3; prev++) {
                    for (int k = 0; k < i; k++) {
                        if (dp[i - 1][prev][k] == -inf)
                            continue;
                        if (cur == prev) {
                            long long val = dp[i - 1][prev][k] +
                                            events[i][cur] -
                                            1LL * decay[cur] * (k + 1);
                            dp[i][cur][k + 1] = max(dp[i][cur][k + 1], val);
                        } else {
                            long long val = dp[i - 1][prev][k] +
                                            events[i][cur] -
                                            transitionCost[prev][cur];
                            dp[i][cur][0] = max(dp[i][cur][0], val);
                        }
                    }
                }
            }
        }
        long long ans = -inf;
        for (int s = 0; s < 3; s++) {
            for (int k = 0; k < n; k++) {
                ans = max(ans, dp[n - 1][s][k]);
            }
        }
        return ans;
    }
};
