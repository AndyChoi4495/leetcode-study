class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:


        '''
        index, height

        stack 

        1   1 
        1   1 
        1   1     1
        1   1     1
        1   1 1 1 1
        1 1 1 1 1 1

        if we found smaller height we need to calculate previous size
        pop it until same height
        we store index and height
        
        '''

        stack = []
        maxArea = 0
        for i, h in enumerate(heights):
            startIdx = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                maxArea = max(maxArea, height * (i - idx))
                startIdx = idx
            stack.append((startIdx, h))

        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea



