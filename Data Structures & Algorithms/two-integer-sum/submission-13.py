class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        hashMap = {}

        for i , a in enumerate(nums):
            if target - a in hashMap:
                return [hashMap[target - a] , i]
            hashMap[a] = i
        
        return []