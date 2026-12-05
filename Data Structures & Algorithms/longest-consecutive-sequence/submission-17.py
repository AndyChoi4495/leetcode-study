class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        # [1, 2, 3, 4, 5] => 5
        # [1, 5, 4, 3, 2] => 5

        numSet = set(nums)

        l = 0
        longest = 0
        for num in numSet:
            length = 0 
            if num - 1 not in numSet:
                length = 1
                while num + length in numSet:
                    length += 1
                longest = max(longest, length)
        return longest
