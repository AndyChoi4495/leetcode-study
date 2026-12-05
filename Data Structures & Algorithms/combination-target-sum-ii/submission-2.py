class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []

        subset = []

        candidates.sort()

        def backtrack(i, cur_sum):
            if cur_sum == target:
                res.append(list(subset))
                return
            if i >= len(candidates) or cur_sum > target:
                return

            subset.append(candidates[i])
            backtrack(i+1, cur_sum + candidates[i])
            subset.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            backtrack(i+1, cur_sum)
        
        backtrack(0,0)
        return res
        