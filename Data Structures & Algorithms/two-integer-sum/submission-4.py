class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        chk = {}

        for i, a in enumerate(nums):
            diff = target - a
            if diff in chk:
                return [chk[diff], i]
            chk[a] = i
        return [] 