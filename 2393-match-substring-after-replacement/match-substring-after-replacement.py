class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n1=len(sub)
        n2=len(s)
        mp={}
        for i,j in mappings:
            if i not in mp:
                mp[i]=[]
            mp[i].append(j)
        
        for i in range(n2-n1+1):                   #compare length of sub substring
            meet=True
            for j in range(n1):
                if s[i+j]!=sub[j] and (sub[j] not in mp or s[i+j] not in mp[sub[j]]):
                    meet=False
                    break
            if meet:
                return True
        return False

                        


