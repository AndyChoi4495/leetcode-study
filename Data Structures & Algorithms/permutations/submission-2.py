class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        # 1, 2, 3

        res = []
        subset = []
        def dfs():
            if len(subset) == len(nums):
                res.append(list(subset))
                return 
            
            for num in nums:
                if num not in subset:
                    subset.append(num)
                    dfs()
                    subset.pop()
        dfs()
        return res
