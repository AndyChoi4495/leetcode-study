class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        l = 0
        window = []
        res = []
        for i in range(k):
            window.append(nums[i])

        def findMax(window):
            maxNum = float('-inf')
            for n in window:
                maxNum = max(maxNum, n)
            return maxNum
        maxNum = findMax(window)
        res.append(maxNum)
        for r in range(k, len(nums)):
            window.remove(nums[l])
            window.append(nums[r])
            l += 1
            maxNum = findMax(window)
            res.append(maxNum)
        return res
