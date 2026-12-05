class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # using binary search to find the target value
        # first find the which row is contain target value
        # after that find the value in certain row

        ROWS = len(matrix)
        COLS = len(matrix[0])

        top = 0
        bot = ROWS - 1

        while top <= bot:
            row =(top + bot) // 2

            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bot = row - 1
            else:
                break
        
        # if target exist in 

        if not (top <= bot):
            return False
        
        row = (top + bot) // 2
        l = 0
        r = COLS - 1

        while l <= r:
            m = (l + r) // 2

            if target > matrix[row][m]:
                l += 1
            elif target < matrix[row][m]:
                r -= 1
            else:
                return True
        
        return False








