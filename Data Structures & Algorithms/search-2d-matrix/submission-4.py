class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        Rows = len(matrix)
        Cols = len(matrix[0])

        
        
        l = 0
        r = Rows * Cols - 1

        while l <= r:
            m = (l + r) // 2
            row = m // Cols
            col = m % Cols
            if target > matrix[row][col]:
                l = m + 1
            elif target < matrix[row][col]:
                r = m - 1
            else:
                return True
        return False