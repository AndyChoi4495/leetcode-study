class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        anw = set()

        for n in nums:
            if n in anw:
                return True
            anw.add(n)     

        return False
     