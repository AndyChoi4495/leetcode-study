class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        longest = 0
        for i, a in enumerate(nums):
            if a - 1 not in numSet:
                length = 1
            
                while a + length in numSet:
                    length += 1
                longest = max(longest, length)
        return longest
