class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        d={}
        def solve(idx,buy):
            if idx>=n:
                return 0
            profit=0
            if (idx,buy) in d:
                return d[(idx,buy)]
            if buy:
                profit=max(-prices[idx]+solve(idx+1,0),solve(idx+1,1))
            else:
                profit=max(prices[idx]+solve(idx+2,1),solve(idx+1,0))
            d[(idx,buy)]= profit
            return d[(idx,buy)]
        return solve(0,1)
