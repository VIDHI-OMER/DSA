from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        V=len(isConnected)
        adj=[[] for _ in range(V)]
        for i in range(V):
            for j in range(V):
                if isConnected[i][j]==1 and i!=j:
                    adj[i].append(j)  
        vis=[0]*V     
        c=0   
        for i in range(V):
            if not vis[i]:
                q=deque()
                q.append(i)
                vis[i]=1
                while q:
                    popped=q.popleft()
                    for nei in adj[popped]:
                        if not vis[nei]:
                            vis[nei]=1
                            q.append(nei)
                c+=1
        return c

        
        
       
        