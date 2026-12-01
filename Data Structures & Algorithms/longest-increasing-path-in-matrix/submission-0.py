class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        dp = {}
        row = len(matrix) 
        col = len(matrix[0])
        directions = [[1,0], [-1,0], [0,1], [0,-1]]
        def dfs(r,c):
            res = 1
            if r < 0 or c < 0 or r >= row or c >= col:
                return res
            if (r,c) in dp:
                return dp[(r,c)]

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < row and 0 <= nc < col and matrix[r][c] < matrix[nr][nc]:
                    res = max(res, 1 + dfs(nr,nc))

            dp[(r,c)] = res
            return res

       
        longest = 0
        for r in range(row):
            for c in range(col):
                longest = max(longest,dfs(r,c))
        
        return longest
            
        