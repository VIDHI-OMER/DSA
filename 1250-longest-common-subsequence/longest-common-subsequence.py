class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n=len(text1)
        m=len(text2)
        d={}
        def solve(idx1,idx2):
            if idx1<0 or idx2<0:
                return 0
            if (idx1,idx2) in d:
                return d[(idx1,idx2)]
            if text1[idx1]==text2[idx2]:
                return 1+solve(idx1-1,idx2-1)
            d[(idx1,idx2)]=max(solve(idx1-1,idx2),solve(idx1,idx2-1))
            return d[(idx1,idx2)]
        return solve(n-1,m-1)
            