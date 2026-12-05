class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ''' 
        find the top frenquent k in the list
        MinHeap
        or 
        hashMap
        '''

        count = {}

        for n in nums:
            count[n] = 1 + count.get(n,0)

        heap = []

        for n in count.keys():
            heapq.heappush(heap, (count[n], n))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res