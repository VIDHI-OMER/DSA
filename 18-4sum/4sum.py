class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n=len(nums)
        nums.sort()
        ans=[]
        if n<4:
            return []
        for i in range(0,n-3):
            if i>0 and nums[i]==nums[i-1]:
                continue
            for l in range(i+1,n-2):
                if l>i+1 and nums[l]==nums[l-1]:
                    continue
                j=l+1
                k=n-1
                while(j<k):
                    if (nums[j]+nums[k]+nums[i]+nums[l]==target):
                        ans.append([nums[i],nums[l],nums[j],nums[k]])
                        k-=1
                        j+=1
                        while j<k and nums[j]==nums[j-1]:
                            j+=1
                        while j<k and nums[k]==nums[k+1]:
                            k -= 1
                    elif nums[i]+nums[j]+nums[k]+nums[l]<target:
                        j+=1
                    else:
                        k-=1
        return ans
                
                     
        