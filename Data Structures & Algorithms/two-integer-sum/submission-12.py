class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ''' 
        using hash map to track. we need to store index and value 
        ex) if target - nums[i] in hash map we return the index 
        nums - sorted does not matter because it said smaller index first
        '''

        num = {}

        for i , a in enumerate(nums):
            n = target - a
            if n in num:
                return [num[n], i]
            num[a] = i

        return  