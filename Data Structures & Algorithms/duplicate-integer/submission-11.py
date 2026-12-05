class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ''' using set() to check it is duplicated  '''

        check = set()

        for n in nums:
            if n in check:
                return True
            check.add(n)

        return False       