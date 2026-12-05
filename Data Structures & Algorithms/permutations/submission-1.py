class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        # find the all possible combinations different orders

        res = []
        subset = []

        def dfs(sub):
            if len(subset) == len(nums):
                res.append(list(subset))
                return
            
         
            
            for num in nums:
                if num not in subset:
                    subset.append(num)
                    dfs(subset)
                    subset.pop()
        dfs(subset)
        return res
                
                        