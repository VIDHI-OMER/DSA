class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        add=sum(nums)
        no=0
        mini=float('inf')
        ans=0
        for i in range(n):
            no+=nums[i]
            rem=add-no
            if i==n-1:
                nd=no//(i+1)    
            else:
                nd=abs((no//(i+1))-(rem//(n-i-1)))
            if nd<mini:
                mini=nd
                ans=i
        return ans