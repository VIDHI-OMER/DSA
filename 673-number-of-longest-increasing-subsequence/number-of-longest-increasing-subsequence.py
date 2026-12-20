class Solution:
    def findNumberOfLIS(self, arr: list[int]) -> int:
        n=len(arr)
        dp=[1]*n
        count=[1]*n
        for i in range(n):
            for j in range(i):
                if arr[i]>arr[j] and dp[i]<dp[j]+1:
                    dp[i]=dp[j]+1
                    count[i]=count[j]
                elif arr[i]>arr[j] and dp[i]==dp[j]+1:
                    count[i]+=count[j]
        maxi=max(dp)
        no=0
        for i in range(n):
            if dp[i]==maxi:
                no+=count[i]
        return no
                
        