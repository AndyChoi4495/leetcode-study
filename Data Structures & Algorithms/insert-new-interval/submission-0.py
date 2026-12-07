class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        res = []
        newStart, newEnd = newInterval

        for arr in intervals:
            i , j = arr
    
            
            if j < newStart or i > newEnd:
                res.append([i,j])
                continue
            else:
                if i < newStart:
                    newStart = i
                if j > newEnd:
                    newEnd = j
        
        res.append([newStart,newEnd])
        res.sort()
        return res
            

