class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # maxHeap

        return heapq.nlargest(k, nums)[-1]