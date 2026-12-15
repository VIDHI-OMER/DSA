class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        maxLis=1
        t=[1]*(len(nums))
        for i in range(len(nums)):
            for j in range(0,i):
                if(nums[j]<nums[i]):
                    t[i]=max(t[i],t[j]+1)
                    maxLis=max(maxLis,t[i])
                
        return maxLis
            