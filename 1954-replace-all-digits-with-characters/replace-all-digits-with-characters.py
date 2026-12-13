class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        s=list(s)
        print(s)
        def rep(c,x):
            pl=ord(s[c])+int(s[x])
            s[x]=chr(pl)
        for i in range(0,n-1,2):
            rep(i,i+1)
        return ''.join(s)
        