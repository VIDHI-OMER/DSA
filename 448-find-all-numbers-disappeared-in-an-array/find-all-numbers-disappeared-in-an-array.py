class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n=len(nums)
        st=set(nums)
        l=[]
        for i in range(1,n+1):
            if i not in st:
                l.append(i)
        return l

        