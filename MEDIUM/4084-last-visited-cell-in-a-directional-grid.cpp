class Solution {
public:
    vector<int> lastVisitedCell(vector<vector<char>>& grid) {
        int m = static_cast<int>(grid.size());
        int n = static_cast<int>(grid[0].size());
        int r = 0;
        int c = 0;
        vector<vector<bool>> visited(m, vector<bool>(n, false));
        visited[0][0] = true;
        while (true) {
            int next_r = r;
            int next_c = c;
            char direction = grid[r][c];
            if (direction == 'R') {
                next_c++;
            } else if (direction == 'L') {
                next_c--;
            } else if (direction == 'D') {
                next_r++;
            } else if (direction == 'U') {
                next_r--;
            }
            if (next_r < 0 || next_r >= m || next_c < 0 || next_c >= n || visited[next_r][next_c]) {
                break;
            }
            r = next_r;
            c = next_c;
            visited[r][c] = true;
        }
        return {r, c};
    }
};
