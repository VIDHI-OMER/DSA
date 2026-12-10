class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        #print(d)
        for i,j in operations:
            if i in d:
                d[j]=d[i]
                del d[i]
        new=[0]*len(nums)
        for i in d:
            new[d[i]]=i
        return new