import itertools

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        

        # count every possible combination
        ''' 
        count be start with 1 or 2 or 3 should be run by len(arr)


        multi start point

         
        '''
        res = []
        subset = []

        def dfs():
            if len(subset) == len(nums) and subset not in res:
                res.append(list(subset))
                return
            
            for num in nums:
                if num not in subset:
                    subset.append(num)
                    dfs()
                    subset.pop()

           
        dfs()
        return res
            

