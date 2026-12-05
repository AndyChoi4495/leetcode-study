class Solution:
    def trap(self, height: List[int]) -> int:
        

        ''' 
        |        1
        |    1   1          
        |    1   1   1     1   1    
        '''

        l = 0 
        r = len(height) - 1
        rightMax = height[r]
        leftMax = height[l]
        res = 0 
        while l < r:
            if leftMax <= rightMax:
                l += 1 # first cannot contain water
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]
            else:
                r -= 1 # first cannot contain water
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]

        return res

