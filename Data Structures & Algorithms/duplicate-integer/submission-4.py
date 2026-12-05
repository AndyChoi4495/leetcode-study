class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        chk = set()

        for n in nums:
            if n in chk:
                return True
            else:
                chk.add(n)
        return False
        