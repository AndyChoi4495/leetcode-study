class Solution:
    def numDecodings(self, s: str) -> int:

        # 1 - 26
        # verify the string how many way I can spilt
        # 11 => AA or K

        # 1234

        ''' 
        dp = { 4: 1, }
         dfs(0)
         res = dfs(1) -> dfs(2) -> dfs(3) -> dfs(4) -> 4 in dp return 1
         res = 1
         dfs(0) -> s[i] is 1 -> dfs(2) -> dfs(3) -> dfs(4) -> return 1
         res = 2
         dp[0] = 2  
         
        '''
        
        dp = {len(s): 1}

        def dfs(i):
            if i in dp:
                return dp[i]
            if s[i] == "0":
                return 0
            
            res = dfs(i+1)
            if i + 1 < len(s) and (s[i] == "1" or s[i] == "2" and s[i+1] in "0123456"):
                res += dfs(i + 2)
            dp[i] = res
            return res

        return dfs(0)