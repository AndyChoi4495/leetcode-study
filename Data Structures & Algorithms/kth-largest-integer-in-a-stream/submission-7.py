import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.minHeap = nums
        heapq.heapify(self.minHeap)
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[0]
        
    # 
    
    # kth = 3
    # 1, 2, 3, 3, 3 => 3

    #  1, 2, 3, 3, 3, 5 => 3
    #   1, 2, 3, 3, 3, 5 ,6 => 3
    #   1, 2, 3, 3, 3, 5, 6, 7 => 5