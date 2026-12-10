class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n=len(s)
        m=len(t)
        d={}
        def solve(i,j):
            if j<0:
                return 1
            if i<0:
                return 0
            if (i,j) in d:
                return d[(i,j)]
            if s[i]==t[j]:
                d[(i,j)]=solve(i-1,j-1)+solve(i-1,j)
            else:
                d[(i,j)]=solve(i-1,j)
            return d[(i,j)]
        return solve(n-1,m-1)
        