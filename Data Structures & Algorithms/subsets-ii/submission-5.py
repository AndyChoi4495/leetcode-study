class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        # return unique combination
        # nums cannnot be empty at least one index

        res = []

        subset = []
        nums.sort()
        def dfs(i):
            if i == len(nums):
                res.append(list(subset))
                return
            if i > len(nums) - 1:
                return
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(i+1)
        dfs(0)
        return res                
        