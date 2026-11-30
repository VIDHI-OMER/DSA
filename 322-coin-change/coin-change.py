class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        n=len(coins)
        dp={}
        def count(i,s):
            if s>amount:
                return float('inf')
            if s==amount:
                return 0
            if i>=n:
                return float('inf')
            if (i,s) in dp:
                return dp[(i,s)]
            take=1+count(i,s+coins[i])
            nottake=count(i+1,s)
            dp[(i,s)]=min(take,nottake)
            return dp[(i,s)]
        ct=count(0,0)
        if ct==float('inf'):
            return -1
        return ct