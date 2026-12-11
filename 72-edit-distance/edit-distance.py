class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n=len(word1)
        m=len(word2)
        d={}
        def solve(i,j):
            if i==n:
                return m-j
            if j==m:
                return n-i
            if word1[i]==word2[j]:
                return solve(i+1,j+1)
            if (i,j) in d:
                return d[(i,j)]
            insert=1+solve(i,j+1)
            delete=1+solve(i+1,j)
            replacee=1+solve(i+1,j+1)
            d[(i,j)]= min(insert,delete,replacee)
            return d[(i,j)]
        return solve(0,0)