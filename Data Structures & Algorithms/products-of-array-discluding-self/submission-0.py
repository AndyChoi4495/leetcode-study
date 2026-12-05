class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0]*len(nums)
        postfix = [0]*len(nums)
        res = [0]*len(nums)
        

        for i in range(len(nums)):
            pre = 1
            pos = 1
            for n in nums[:i]: 
                
                pre *= n
            prefix[i] = pre
            for j in range(i+1,len(nums)):
                pos = pos*nums[j]
            postfix[i] = pos
            res[i] = postfix[i] * prefix[i]
        
        return res    






            

        

            
        