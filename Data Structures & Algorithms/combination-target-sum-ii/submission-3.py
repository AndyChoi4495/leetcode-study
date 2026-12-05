class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        # you can only use candiadates duplicated number can be used if
        # candiadates has multiple numbers
        # ex) candidates = [1,1,1,1,1] and target is 5 
        # res = [1,1,1,1,1]
        # to verify if same number used, we need to skip used number
        # if we have 1,1,1,2 and target is 3
        # if do not filter the 1, it will have duplicated answers

        res = []

        subset = []
        candidates.sort()
        def dfs(i, cur_sum):
            if cur_sum == target:
                res.append(list(subset))
                return
            
            if cur_sum > target or i == len(candidates):
                return
            
            subset.append(candidates[i])
            dfs(i+1, cur_sum + candidates[i])
            subset.pop()
            
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            
            dfs(i + 1, cur_sum)

        dfs(0, 0)
        return res



