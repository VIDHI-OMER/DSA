class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n=len(bloomDay)
        l=min(bloomDay)
        r=max(bloomDay)
        ans=-1
        def solve(mid):
            c=0
            b=0
            for i in bloomDay:
                if i<=mid:
                    c+=1
                    if c==k:
                        b+=1
                        c=0
                else:
                    c=0
            return b>=m
        while l<=r:
            mid=(l+r)//2
            if solve(mid):
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
        