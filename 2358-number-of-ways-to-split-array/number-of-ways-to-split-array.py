class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        n=len(nums)
        first=[0]*n
        first[0]=nums[0]
        second=[0]*n
        second[n-1]=nums[n-1]
        c=0
        for i in range(1,n):
            first[i]=first[i-1]+nums[i]
        for i in range(n-2,-1,-1):
            second[i]=second[i+1]+nums[i]
        for i in range(n-1):
            if first[i]>=second[i+1]:
                c+=1
        return c
