class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n=len(s)
        dp={}
        s2=s[::-1]
        def solve(i,j):
            if i<0 or j<0:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            if s[i]==s2[j]:
                dp[(i,j)]=1+solve(i-1,j-1)
            else:
                dp[(i,j)]=max(solve(i-1,j),solve(i,j-1))
            return dp[(i,j)]
            
        return solve(n-1,n-1)

            
        