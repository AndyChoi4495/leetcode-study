class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        # run throw all the possible combination, but no duplicates subset
        # to avoid the subset, need to fillter duplicates number
        # 1,2,1  1 -> 2 , sort() 1,1,2 

        res = []
        subset = []

        nums.sort()

        def dfs(i):
            if i >= len(nums):
                res.append(list(subset))
                return
            
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(i+1)
        dfs(0)
        return res
                
