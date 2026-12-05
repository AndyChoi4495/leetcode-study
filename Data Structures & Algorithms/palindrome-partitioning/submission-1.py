class Solution:
    def partition(self, s: str) -> List[List[str]]:

        # helper fucntion for check palindrome, s is all lower case alphabet
        # backtracking 
        # split s into substring so if ex) abab => cannot baab 
        def is_palindrome(word: str) -> bool:

            l = 0
            r = len(word) - 1


            while l < r:
                if word[l] != word[r]:
                    return False
                l += 1
                r -= 1      
                
            return True
            
        res = []
        subset = []
        def backtrack(start):
            if start == len(s):
                res.append(list(subset))
                return

            for end in range(start, len(s)):
                substring = s[start: end + 1]
                if is_palindrome(substring):
                    subset.append(substring)
                    backtrack(end + 1)
                    subset.pop()
            
        
        backtrack(0)
        return res
            


        