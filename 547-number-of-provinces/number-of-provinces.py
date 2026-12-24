class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        V=len(isConnected)
        adj=[[] for _ in range(V)]
        for i in range(V):
            for j in range(V):
                if isConnected[i][j]==1 and i!=j:
                    adj[i].append(j)           
        c=0
        vis=[0]*V
        def dfs(node):
            vis[node]=1
            for nei in adj[node]:
                if not vis[nei]:
                    dfs(nei)
        for i in range(V):
            if not vis[i]:
                dfs(i)
                c+=1
        return c
        
        
       
        