class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l = 0
        r = len(heights) - 1
        mAmount = 0
        while l < r:
            lgn = r - l 
            h = min(heights[l], heights[r])
            mAmount = max(mAmount, lgn * h)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return mAmount