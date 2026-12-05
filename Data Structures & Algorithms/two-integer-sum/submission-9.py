class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ''' 
        using hash map to track. we need to store index and value 
        ex) if target - nums[i] in hash map we return the index 
        nums - is it sorted? if sorted, we can use the hashMap
        '''

        hashMap = {}

        for i, n in enumerate(nums):
            if target - n in hashMap:
                return [hashMap[target - n], i]
            hashMap[n] = i