class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        res = []
        # 1 1 2 3 4 5
        
        for i , a in enumerate(nums):
            if a > 0: # if a > 0 cannot find the threeSum == 0 because array is sorted
                break
            
            if i > 0 and nums[i - 1] == a:
                continue # if duplicated num skip it

            l = i + 1
            r = len(nums) - 1

            while l < r:
                total = a + nums[l] + nums[r]

                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([a, nums[l], nums[r]])
                    r -= 1
                    l += 1
                    while nums[l - 1] == nums[l] and l < r:
                        l += 1
        return res






