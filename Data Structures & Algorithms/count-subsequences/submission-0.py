class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        if len(t) > len(s):
            return 0
        
        dp = {}

        def dfs(i,j):
            res = 0
            if j == len(t):
                res += 1
                return res
            if i == len(s) and j != len(t):
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            
            if s[i] == t[j]:
                res +=  dfs(i+1,j+1)
            res += dfs(i+1,j)

            dp[(i,j)] = res
            return res
        
        return dfs(0,0)
        