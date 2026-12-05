class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        ''' 
        3 4 5 6 1 2

        0 1 2 3 4 5

        2 3 4 5 6 1 
                 
        '''

        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if target == nums[m]:
                return m

            if nums[l] <= nums[m]:
                # left side is sorted
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
                

            else:
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        return -1
            