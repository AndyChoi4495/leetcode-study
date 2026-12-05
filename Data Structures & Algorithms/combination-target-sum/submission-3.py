class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        # nums[i] can be used multiple times but each combination should be 
        # unique

        res = []

        subset = []

        def dfs(i, cur_sum):

            if cur_sum == target:
                res.append(list(subset))
                return
            if cur_sum > target or i >= len(nums):
                return
            subset.append(nums[i])
            dfs(i, cur_sum + nums[i])
            subset.pop()
            dfs(i+1, cur_sum)
        dfs(0 , 0)
        return res