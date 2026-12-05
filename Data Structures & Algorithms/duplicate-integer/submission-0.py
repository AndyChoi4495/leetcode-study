class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        anw = set()

        for n in nums:
            if n in anw:
                return True
            else: 
                anw.add(n)
        return False                 