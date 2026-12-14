class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n=len(prices)
        d={}
        def solve(idx,st,c):
            if idx==n or c==k:
                return 0
            if (idx,st,c) in d:
                return d[(idx,st,c)]
            profit=0
            if st:
                profit=max(-prices[idx]+solve(idx+1,0,c),solve(idx+1,1,c))
            else:
                profit=max(prices[idx]+solve(idx+1,1,c+1),solve(idx+1,0,c))
            d[(idx,st,c)]=profit
            return d[(idx,st,c)]
        return solve(0,1,0)
        