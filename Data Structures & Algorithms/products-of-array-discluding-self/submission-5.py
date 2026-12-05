class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        

        ''' 
        1 2 4 6

        48 24 6 1

        1  1  2  8        
        '''

        pre = []
        suf = []
        res = []

        preTotal = 1
        sufTotal = 1
        for i in range(len(nums)):
            pre.append(preTotal)
            preTotal *= nums[i]

            #  i 4 3 2 1 
            #  j 3
        for i in range(len(nums) - 1, -1 , -1):
            suf.insert(0, sufTotal)
            sufTotal *= nums[i]
        
        for i in range(len(nums)):
            temp = pre[i] * suf[i]
            res.append(temp)
        return res