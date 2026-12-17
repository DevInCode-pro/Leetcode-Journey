from collections import deque


class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m,n=len(grid),len(grid[0])
        dirs=((-1,0),(0,1),(1,0),(0,-1))
        dist=[[-1]*n for _ in range(m)]
        q=deque()
        for r in range(m):
            for c in range(n):
                for d ,(dr,dc)in enumerate(dirs):
                    nr,nc=r+dr,c+dc
                    if(grid[r][c]>>d&1)and not(0<=nr<m and 0<=nc<n):
                        if dist[r][c]== -1:
                            dist[r][c]=1
                            q.append((r,c))
        while q:
            r,c=q.popleft()
            if[r,c]==target:
                return dist[r][c]
            for d,(dr,dc)in enumerate(dirs):
                nr,nc=r+dr,c+dc
                if (grid[r][c]>>d&1)and 0<=nr< m and 0<=nc <n and dist[nr][nc]== -1:
                    dist[nr][nc]=dist[r][c]+1
                    q.append((nr,nc))
        return -1
