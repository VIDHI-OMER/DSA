class Solution:
    def lengthOfLIS(self, arr: list[int]) -> int:
        n=len(arr)
        if n==0:
            return 0
        lst=[arr[0]]
        def bst(tar):
            l=0
            r=len(lst)-1
            ans=-1
            while(l<=r):
                mid=(l+r)//2
                if lst[mid]>=tar:
                    ans=mid
                    r=mid-1
                elif lst[mid]<tar:
                    l=mid+1
            return ans

        for i in range(1,n):
            if lst[-1]<arr[i]:
                lst.append(arr[i])
            else:
                idx=bst(arr[i])
                lst[idx]=arr[i]
        return len(lst)

