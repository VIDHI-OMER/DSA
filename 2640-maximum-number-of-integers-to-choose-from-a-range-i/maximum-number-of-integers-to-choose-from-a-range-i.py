class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        poss=[]
        st=set(banned)
        for i in range(1,n+1):
            if i not in st:
                poss.append(i)
        print(poss)
        n=len(poss)
        i=j=0
        s=0
        maxi=0
        while(j<n):
            s+=poss[j]
            while s>maxSum:
                s-=poss[i]
                i+=1
            maxi=max(maxi,j-i+1)
            j+=1
        return maxi
        
