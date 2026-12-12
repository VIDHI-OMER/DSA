class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nt=[]
        for i in nums:
            nt.append(abs(i))
        nt.sort(reverse=True)
        return nt[0]*nt[1]*(10**5)