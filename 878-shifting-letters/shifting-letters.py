class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        n=len(s)
        pref=[0]*n
        pref[n-1]=shifts[n-1]
        for i in range(n-2,-1,-1):
           pref[i]=pref[i+1]+shifts[i]
        s=list(s)
        for i in range(n):
            x=ord(s[i])-ord('a')
            x=(x+pref[i])%26
            s[i]=chr(x+ord('a'))
        return ''.join(s)
