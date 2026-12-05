class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        l = 0
        r = k
        res = []
        while r <= len(nums):
            subArr = []
            for i in range(l, r):
                subArr.append(nums[i])
            l += 1
            r += 1
            res.append(max(subArr))
        return res
                
        