class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        dp = {}

        def dfs(i,a):
            if a == 0:
                return 1
            if a < 0 or i >= len(coins):
                return 0
            
            if (i,a) in dp:
                return dp[(i,a)]
            skip = dfs(i + 1, a)
            use = dfs(i, a - coins[i])

            dp[(i, a)] = skip + use
            return dp[(i,a)]
        return dfs(0, amount)