class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        n=len(nums)
        l=max(nums)
        r=sum(nums)
        ans=0
        def solve(mid):
            c=0
            s=0
            for i in nums:
                if s+i<=mid:
                    s+=i
                else:
                    c+=1
                    s=i
            if s:
                c+=1
            return c<=k
        while(l<=r):
            mid=(l+r)//2
            if solve(mid):
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
        