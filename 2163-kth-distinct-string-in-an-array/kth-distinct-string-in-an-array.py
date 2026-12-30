class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        st=[]
        for i in d:
            if d[i]==1:
                st.append(i)
        print(st)
        if len(st)<k:
            return ''
        return st[k-1]