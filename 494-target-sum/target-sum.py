class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n=len(nums)
        d={}
        def solve(i,s):
            if i==n:
                if s==target:
                    return 1
                return 0
            if (i,s) in d:
                return d[(i,s)]
            take=solve(i+1,s+nums[i])
            nottake=solve(i+1,s-nums[i])
            d[(i,s)]=take+nottake
            return d[(i,s)]

        return solve(0,0)
        