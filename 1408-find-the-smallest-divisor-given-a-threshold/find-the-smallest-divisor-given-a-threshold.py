class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        l=1
        r=max(nums)
        ans=0
        def solve(mid):
            c=0
            for i in nums:
                c+=math.ceil(i/mid)
            return c<=threshold
        while(l<=r):
            mid=(l+r)//2
            if solve(mid):
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
        