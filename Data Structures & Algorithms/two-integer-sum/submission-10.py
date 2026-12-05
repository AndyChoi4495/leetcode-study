class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ''' 
        using hash map to track. we need to store index and value 
        ex) if target - nums[i] in hash map we return the index 
        nums - sorted does not matter because it said smaller index first
        '''

        hashMap = {}

        for i , n in enumerate(nums):
            if target - n in hashMap:
                return [hashMap[target - n], i]
            hashMap[n] = i
        
        return -1
       