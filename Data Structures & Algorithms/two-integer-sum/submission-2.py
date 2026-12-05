class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}

        for i, n in enumerate(nums):
            diff = target - nums[i]
            #  + num[j] = target - nums[i]
            if diff in h:
                return [h[diff], i]
            h[n] = i
        return []
        