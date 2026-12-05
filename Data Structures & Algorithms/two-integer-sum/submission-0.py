class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr = {}

        for i in range(len(nums)-1):
            t = target - nums[i]
            for j in range(i+1,len(nums)):
                if t == nums[j]:
                    return [i,j]
                  


   
