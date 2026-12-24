class Solution:
    def numTimesAllBlue(self, flips: list[int]) -> int:
        n=len(flips)
        maxi=0
        c=0
        for i in range(n):
            maxi=max(maxi,flips[i])
            if maxi==i+1:
                c+=1
        return c
