class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        chk = {}

        for i , n in enumerate(nums):
            diff = target - n
            if diff in chk:
                return [chk[diff], i]
            chk[n] = i
        
        return []

        