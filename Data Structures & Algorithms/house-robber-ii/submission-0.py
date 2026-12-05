class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        else:
            return max(self.helper(nums[1:]), self.helper(nums[:-1]))


    def helper(self, nums):
        rob1 = 0
        rob2 = 0

        for n in nums:
            maxRob = max(n + rob1, rob2) # 0, 2 or 1
            rob1 = rob2 
            rob2 = maxRob
        return rob2
        