class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        d={}
        def solve(idx,buy):                # 1-->'buy'   || 2-->'cant buy'
            if idx==n:
                return 0
            profit=0
            if (idx,buy) in d:
                return d[(idx,buy)]
            #allowed to buy (if buying we will do minus for profit so have took that)
            if buy:                #took to buy or not
                profit=max(-prices[idx]+solve(idx+1,0),solve(idx+1,1))
            else:                  #took to sell or not
                profit=max(prices[idx]+solve(idx+1,1),solve(idx+1,0))
            d[(idx,buy)]=profit
            return d[(idx,buy)]
        return solve(0,1)


