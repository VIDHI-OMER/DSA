class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        for i in s:
            
            if st and (abs(ord(st[-1])-ord(i))==1 or abs(ord(st[-1])-ord(i))==25):
                st.pop()
            else:
                st.append(i)
        return ''.join(st)