class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        n=len(words)
        words.sort(key=len)
        dp=[1]*n
        maxi=0
        def check(s1,s2):
            if len(s1)!=len(s2)+1:
                return False
            i=j=0
            while(i<len(s1)):
                if j<len(s2) and s1[i]==s2[j]:
                    j+=1
                i+=1
            return j==len(s2)
        for i in range(n):
            for j in range(i):
                if check(words[i],words[j]) and 1+dp[j]>dp[i]:
                    dp[i]=1+dp[j]
            if maxi<dp[i]:
                maxi=dp[i]
        return maxi


        