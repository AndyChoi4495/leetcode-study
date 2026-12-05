class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        window = []
        result = []
        
        for i in range(k):
            window.append(nums[i])

        def findMax(window):
            maxNum = float('-inf')
            for n in window:
                maxNum = max(maxNum, n)
            return maxNum

        maxNum = findMax(window)      
        result.append(maxNum)

        for r in range(k, len(nums)):
            window.append(nums[r])
            window.remove(nums[l])
            maxNum = findMax(window)
            result.append(maxNum)                   
            l += 1
        return result


        