class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashNum = {}

        for i , a in enumerate(nums):
            if target - a in hashNum:
                return [hashNum[target - a], i]
            
            hashNum[a] = i
        
        return []




        