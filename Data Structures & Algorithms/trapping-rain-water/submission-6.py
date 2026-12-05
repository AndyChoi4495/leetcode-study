class Solution:
    def trap(self, height: List[int]) -> int:
        # l, r 
        # l = 2 r = 3 -> [2,0,3] => only 2
        # l = 2 r = 3 -> [2,1,3] => only 1


        leftMax = height[0]
        rightMax = height[-1]

        l = 0
        r = len(height) - 1
        res = 0
        while l < r:
            if leftMax <= rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]

            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]

        return res