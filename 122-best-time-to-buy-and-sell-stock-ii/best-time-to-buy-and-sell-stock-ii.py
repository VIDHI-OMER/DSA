class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        dp=[[0]*2 for _ in range(n+1)]
        dp[n][0]=dp[n][1]=0
        for i in range(n-1,-1,-1):
            for buy in range(0,2):
                if buy:
                    pro=max(-prices[i]+dp[i+1][0],dp[i+1][1])
                else:
                    pro=max(prices[i]+dp[i+1][1],dp[i+1][0])
                dp[i][buy]=pro
        return dp[0][1]