class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hashSet = set(nums)
        res = 0
        for n in nums:
            cnt = 1
            while n+1 in hashSet:
                cnt += 1
                n += 1
            res = max(res, cnt)
        return res



