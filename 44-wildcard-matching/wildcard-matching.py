class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n=len(s)
        m=len(p)
        dp=[[0]*(m+1) for _ in range(n+1)]
        dp[0][0]=1  
        for j in range(1,m+1):
            f=1
            for k in range(1,j+1):
                if p[k-1]!='*':
                    f=0
                    break
            dp[0][j]=f
        for j in range(1,m+1):
            for i in range(1,n+1):
                if s[i-1]==p[j-1] or p[j-1]=='?':
                    dp[i][j]=dp[i-1][j-1]
                elif p[j-1]=='*':
                    dp[i][j]=dp[i-1][j] or dp[i][j-1]
                else:
                    dp[i][j]=0  
        if dp[n][m]==0:
            return False
        return True
                

        