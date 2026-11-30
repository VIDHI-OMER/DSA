class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n=len(coins)
        dp={}
        def solve(i,s):
            if s>amount:
                return 0
            if s==amount:
                return 1
            if i>=n:
                return 0
            if (i,s) in dp:
                return dp[(i,s)]
            take=solve(i,s+coins[i])
            nottake=solve(i+1,s)
            dp[(i,s)]=take+nottake
            return dp[(i,s)]
        return solve(0,0)
        
        
