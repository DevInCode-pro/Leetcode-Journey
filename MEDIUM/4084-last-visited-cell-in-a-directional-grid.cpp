class Solution {
public:
    vector<int> lastVisitedCell(vector<vector<char>>& grid) {
        int m=grid.size(),n=grid[0].size(),r=0,c=0;
        vector<vector<bool>>visited(m,vector<bool>(n));
        vector<int>{r,c};
        visited[0][0]=true;
        int next_r=0,next_c=0;
        while(true){
            int next_r=r,next_c=c;
            char direction = grid[r][c];
        if (direction=='R'){
            next_c++;
        }
        if (direction=='L'){
            next_c--;
        }  
        if (direction=='D'){
            next_r++;
        }
        if (direction=='U'){
            next_r--;
        }
        if (next_r<0 || next_r>=m || next_c<0 || next_c>=n || visited[next_r][next_c]){
            break;
        }
    
        r=next_r;
        c=next_c;
        visited[r][c]=true;
    }
        return {r,c};
    }
};