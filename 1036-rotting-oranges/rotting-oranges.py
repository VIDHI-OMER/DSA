from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        q=deque()
        vis=[[0]*m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if grid[i][j]==2:
                    q.append(((i,j),0))
                    vis[i][j]=2
                else:
                    vis[i][j]=0

        
        tym=0
        row=[-1,0,1,0]
        col=[0,1,0,-1]
        while q:
            
            r,t=q.popleft()
            tym=max(tym,t)
            for i in range(4):
                rr=r[0]+row[i]
                cc=r[1]+col[i]
                if rr>=0 and rr<n and cc>=0 and cc<m and vis[rr][cc]!=2 and grid[rr][cc]==1:
                    q.append(((rr,cc),t+1))
                    vis[rr][cc]=2
        for i in range(n):
            for j in range(m):
                if vis[i][j]!=2 and grid[i][j]==1:
                    return -1
        return tym
