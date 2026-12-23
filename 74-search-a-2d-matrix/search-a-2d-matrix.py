class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n=len(matrix)
        m=len(matrix[0])
        i=0
        j=m*n-1
        while(i<=j):
            mid=(i+j)//2
            if(matrix[mid//m][mid%m]>target):
                j=mid-1
            elif(matrix[mid//m][mid%m]<target):
                i=mid+1
            else:
                return True
        return False