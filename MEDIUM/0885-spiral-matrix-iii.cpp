class Solution {
public:
    vector<vector<int>> spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int i = rStart;
        int j = cStart;
        int diri = 0;
        int dirj = 1;
        int twice = 2;
        vector<vector<int>> res;
        int moves = 1;
        int next_moves = 2;
        size_t total = static_cast<size_t>(rows) * static_cast<size_t>(cols);

        while (res.size() < total) {
            if (i >= 0 && i < rows && j >= 0 && j < cols) {
                res.push_back({i, j});
            }

            i += diri;
            j += dirj;
            moves -= 1;
            if (moves == 0) {
                int temp = diri;
                diri = dirj;
                dirj = -temp;
                twice -= 1;
                if (twice == 0) {
                    twice = 2;
                    moves = next_moves;
                    next_moves += 1;
                } else {
                    moves = next_moves - 1;
                }
            }
        }
        return res;
    }
};
