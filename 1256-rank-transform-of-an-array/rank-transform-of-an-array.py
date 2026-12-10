class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        nums=sorted(arr)
        d={}
        c=1
        l=[]
        for i in nums:
            if i not in d:
                d[i]=c
                c+=1
        for i in arr:
            l.append(d[i])
        return l