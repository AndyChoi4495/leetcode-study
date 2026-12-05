class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        # 1, 2, 3
        # choose add or not
        ''' 
                    [1]                     []
            [1,2]       [1]             [2]        []
        [1,2,3]  [1,2]  [1,3]   [1]   [2,3]  [2]  [3]   []

        
        '''
        res = []
        subset = []
        def backtrack(i):
            if i >= len(nums):
                res.append(list(subset))
                return
            
            subset.append(nums[i])
            backtrack(i + 1)
            subset.pop()
            backtrack(i + 1)
        
        backtrack(0)
        return res