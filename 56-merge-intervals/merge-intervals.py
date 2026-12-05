class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x:x[0])
        l=[]
        l.append(intervals[0])
        
        for i,j in intervals[1:]:
            if l[-1][1]>=i:
                l[-1][1]=max(l[-1][1],j)  
            else:
                l.append([i,j])
        return l

        
        
        