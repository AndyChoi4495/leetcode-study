class Solution:
    def maxArea(self, heights: List[int]) -> int:


        maxSize = 0

        l = 0
        r = len(heights) - 1

        while l < r:

            h = r - l
            v = min(heights[l], heights[r])
            size = v * h
            maxSize = max(size, maxSize)

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return maxSize
        