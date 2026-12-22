class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n=len(s)
        mp={}
        c=0
        for i in s:
            mp[i]=mp.get(i,0)+1
        values=sorted(mp.values(),reverse=True)
        print(values)
        if len(values)<=k:
            return 0
        return sum(values[k:])
        
