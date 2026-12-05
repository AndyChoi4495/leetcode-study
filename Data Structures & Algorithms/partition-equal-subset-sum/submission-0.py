class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        if sum(nums) % 2:
            return False
        
        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(len(nums) - 1, -1, -1):
            nxtDP = set()
            for t in dp:
                nxtDP.add(t + nums[i])
                nxtDP.add(t)
            dp = nxtDP
        return True if target in dp else False