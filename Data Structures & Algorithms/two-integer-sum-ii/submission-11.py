class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        hashSet = {}

        for i, n in enumerate(numbers):
            diff = target - n
            if diff in hashSet:
                return [hashSet[diff], i + 1]
            else:
                hashSet[n] = i + 1 
        


        
        
            