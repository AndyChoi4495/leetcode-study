class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []

        subset = []
        candidates.sort()
        def dfs(i, cur_sum):
            if cur_sum == target and subset not in res:
                res.append(list(subset))
                return

            if i == len(candidates) or cur_sum > target:
                return

            

            if target - cur_sum < candidates[i]:
                return 
            subset.append(candidates[i])
            dfs(i + 1, cur_sum + candidates[i] )

            subset.pop()
            dfs(i+1, cur_sum)

        dfs(0, 0)
        return res
        