class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n=len(prices)
        d={}
        def solve(idx,buy):
            if idx==n:
                return 0
            if (idx,buy) in d:
                return d[(idx,buy)]
            profit=0
            if buy:
                profit=max(-prices[idx]+solve(idx+1,0),solve(idx+1,1))
            else:
                profit=max(prices[idx]+solve(idx+1,1)-fee,solve(idx+1,0))
            d[(idx,buy)]=profit
            return profit
        return solve(0,1)