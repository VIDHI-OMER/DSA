class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n=len(land)
        m=len(land[0])
        stI=-1
        stJ=-1
        edI=-1
        edJ=-1
        l=[]
        vis=[[False]*m for _ in range(n)]
        def dfs(i,j):
            nonlocal edI,edJ
            if i>=n or i<0 or j>=m or j<0 or land[i][j]==0 or vis[i][j]:
                return 
            vis[i][j]=True
            edI=max(edI,i)
            edJ=max(edJ,j)
            dfs(i-1,j)
            dfs(i,j-1)
            dfs(i+1,j)
            dfs(i,j+1)
        for i in range(n):
            for j in range(m):
                if land[i][j]==1 and vis[i][j]==False:
                    stI,stJ,edI,edJ=i,j,i,j
                    dfs(i,j)
                    l.append([stI,stJ,edI,edJ])
        return l

            
