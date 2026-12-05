class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        # find the all path
        # 
        # 1,2,3,4 => {} , 1, 2, 3, 4, 12, 13, 14, 23, 24, 34, 123, 124, 234, 1234
        # 
        
        res = []

        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
        
        dfs(0)
        return res
        
            