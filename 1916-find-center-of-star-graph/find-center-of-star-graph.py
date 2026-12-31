class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        mp={}
        n=len(edges)
        for i,j in edges:
            mp[i]=mp.get(i,0)+1
            mp[j]=mp.get(j,0)+1
        for i in mp:
            if mp[i]==n:
                return i
