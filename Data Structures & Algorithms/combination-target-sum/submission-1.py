class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        # backtracking but could have unlimited number of times ex) in array has 2, but it could use 2 n-times
        # how can I add same number?? dfs target - nums[i] until larger than 0

        res = []
        subset = []

        def dfs(index, cur_sum):
            if cur_sum == target:
                res.append(subset.copy())
                return

            if cur_sum > target or index >= len(nums):
                return

            subset.append(nums[index])
            dfs(index, cur_sum + nums[index])

            subset.pop()
            dfs(index+1, cur_sum)

        dfs(0, 0)
        return res
            
        