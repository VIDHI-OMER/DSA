class Solution:
    def findMin(self, nums: list[int]) -> int:
        n=len(nums)
        i=0
        j=n-1
        while(i<j):
            mid=(i+j)//2
            if nums[mid]<nums[j]:
                j=mid
            else:
                i=mid+1
        return nums[i]
        