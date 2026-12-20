class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        s=0
        for i in range(n):
            maxi=nums[i]
            mini=nums[i]
            for j in range(i+1,n):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                s+=maxi-mini
        return s
