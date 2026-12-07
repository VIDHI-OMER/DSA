class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n=len(hamsters)
        hamsters=list(hamsters)
        print(hamsters)
        def check(first):
            if first-1>=0:
                if hamsters[first-1]=='F' :
                    return True
            if first+1<n:
                if hamsters[first+1]=='F':
                    return True
            return False
        c=0
        for i in range(n):
            if hamsters[i]=='H':
                if check(i)==False:
                    if i+1<n and hamsters[i+1]=='.':
                        hamsters[i+1]='F'
                        c+=1
                    elif i-1>=0 and hamsters[i-1]=='.':
                        hamsters[i-1]='F'
                        c+=1
                    else:
                        return -1
        return c
            
        