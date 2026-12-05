class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        # helper function for isPalindrome

        res = []
        subset = []

        def isPali(self, s, l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l, r = l + 1, r - 1
            return True

        def backtrack(i):
            if i >= len(s):
                res.append(list(subset))
                return

            for j in range(i, len(s)):
                if isPali(self, s, i, j):
                    subset.append(s[i : j + 1])
                    backtrack(j+1)
                    subset.pop()
        backtrack(0)
        return res 



