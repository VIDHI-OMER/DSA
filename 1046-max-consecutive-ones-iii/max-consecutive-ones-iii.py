class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n=len(nums)
        maxi=0
        i=j=0
        mp={}
        while(j<n):
            mp[nums[j]]=mp.get(nums[j],0)+1
            while mp.get(0,0)>k:
                mp[nums[i]]-=1
                if mp[nums[i]]==0:
                    del mp[nums[i]]
                i+=1
            maxi=max(maxi,j-i+1)
            j+=1
        return maxi