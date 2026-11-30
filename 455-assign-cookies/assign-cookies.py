class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        s.sort()
        g.sort()
        c=0
        i=j=0
        while (i<len(g) and j<len(s)):
            if s[j] >= g[i]:
                c+=1
                i+=1
            j+=1
        return c
            
        