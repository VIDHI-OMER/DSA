class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        mp={}
        l=[]
        for i in bulbs:
            mp[i]=mp.get(i,0)+1
        for i in mp:
            if mp[i]%2!=0:
                l.append(i)
        
        return l

