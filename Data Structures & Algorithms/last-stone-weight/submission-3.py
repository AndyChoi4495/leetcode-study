import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        # select two heaviest stone and smash it 
        # if they are same weight it will remove
        # if not , abs(y-x) left in array
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)
        while len(max_heap) > 1:
            
            
            largest = -heapq.heappop(max_heap)
            second = -heapq.heappop(max_heap)
            if largest != second:
                new_weight =  largest - second 
                heapq.heappush(max_heap, -new_weight)
            else:
                continue
        
        return -max_heap[0] if max_heap else 0