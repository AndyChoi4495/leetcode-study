class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}

        def dfs(i, j):
            if i == len(nums):
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            
            LIS = dfs(i+1, j)

            if j == -1 or nums[i] > nums[j]:
                LIS = max(LIS, 1 + dfs(i+1, i))
            
            memo[(i, j)] = LIS

            return LIS

        # Increase recursion depth for large inputs
        sys.setrecursionlimit(2000)
        return dfs(0, -1)
