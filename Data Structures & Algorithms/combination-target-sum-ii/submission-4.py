class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        candidates.sort()
        # 1, 2, 2, 4, 5, 6, 9
        def dfs(i, curSum):
            if  curSum == target:
                res.append(list(subset))
                return
            if i == len(candidates) or curSum > target:
                return
            
            
            
            subset.append(candidates[i])
            dfs(i+1, curSum + candidates[i])
            subset.pop()
            while i < len(candidates) - 1 and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i+1, curSum)
        dfs(0,0)
        return res

        