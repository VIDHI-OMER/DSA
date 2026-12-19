class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        l=''
        for word in words:

            l+=word
            if l==s:
                return True
            if len(l)>len(s):
                return False
        return False