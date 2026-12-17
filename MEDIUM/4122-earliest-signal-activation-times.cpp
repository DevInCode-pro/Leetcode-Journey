class Solution {
public:
    vector<long long> earliestActivationTimes(int n, vector<vector<int>>& edges,
                                              vector<int>& requiredSignals) {
        vector<vector<pair<int, int>>> adj(n);
        for (size_t i = 0; i < edges.size(); ++i) {
            adj[edges[i][0]].push_back({edges[i][1], edges[i][2]});
        }
        vector<long long> dist(n, -1);
        vector<int> cnt(n, 0);
        priority_queue<pair<long long, int>, vector<pair<long long, int>>,
                       greater<pair<long long, int>>>
            pq;

        pq.push({0, 0});
        while (!pq.empty()) {
            long long t = pq.top().first;
            int u = pq.top().second;
            pq.pop();
            if (dist[u] != -1) {
                continue;
            }
            if (u != 0) {
                cnt[u]++;
                if (cnt[u] < requiredSignals[u]) {
                    continue;
                }
            }

            dist[u] = t;
            for (size_t i = 0; i < adj[u].size(); ++i) {
                int v = adj[u][i].first;
                int w = adj[u][i].second;
                if (dist[v] == -1) {
                    pq.push({t + w, v});
                }
            }
        }

        return dist;
    }
};
