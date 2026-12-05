class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        res = n * [0]
        pref = n * [0]
        suff = n * [0]

        pref[0] = suff[n - 1] = 1
        # 1, 2, 3, 4
        # pref  => 1, 1, 2, 6
        # suff => 24 12 4, 1
        for i in range(1, n):
            pref[i] = nums[i - 1] * pref[i - 1]
        for i in range(n - 2, -1, -1):
            suff[i] = nums[i + 1] * suff[i + 1]
        for i in range(n):
            res[i] = pref[i] * suff[i]
        return res