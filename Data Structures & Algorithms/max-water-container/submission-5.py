class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l = 0
        r = len(heights) - 1
        largest = 0
        while l < r:
            height = min(heights[l], heights[r])
            size = (r - l) * height
            largest = max(size, largest)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return largest