from collections import deque
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        m=len(mat)
        n=len(mat[0])
        vis=[[0]*n for _ in range(m)]
        dis=[[0]*n for _ in range(m)]
        q=deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    q.append(((i,j),0))
                    vis[i][j]=1
        row=[0,1,0,-1]
        col=[1,0,-1,0]
        while q:
            pir,ct=q.popleft()
            dis[pir[0]][pir[1]]=ct
            for i in range(4):
                nr=pir[0]+row[i]
                nc=pir[1]+col[i]
                if nr>=0 and nr<m and nc>=0 and nc<n and vis[nr][nc]==0:
                    vis[nr][nc]=1
                    q.append(((nr,nc),ct+1))
        return dis