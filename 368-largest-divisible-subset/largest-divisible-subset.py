class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        n=len(nums)
        nums.sort()
        dp=[1]*n
        hash=[0]*n
        maxi=1
        lst=0
        for i in range(n):
            hash[i]=i
            for j in range(i):
                if nums[i]%nums[j]==0 and dp[i]<dp[j]+1:
                    dp[i]=dp[j]+1
                    hash[i]=j
            if dp[i]>maxi:
                maxi=dp[i]
                lst=i
        temp=[]
        while(hash[lst]!=lst):
            temp.append(nums[lst])
            lst=hash[lst]
        temp.append(nums[lst])
        temp.reverse()
        return temp
            

            
            

                
        