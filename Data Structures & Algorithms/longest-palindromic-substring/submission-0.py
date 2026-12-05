class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = []

        length = 0
        char = ""
        for l in range(len(s)):
            for r in range(l,len(s)):
                char = s[l:r+1]
                if self.isPali(char):
                    if len(char) > length:
                        if res:
                            res.pop()
                        res.append(char)
                        length = len(char)

        
        
        return res[0]

             


    
    def isPali(self, s:str) -> bool:
        l = 0
        r = len(s) - 1

        while l < r:
            if s[l] != s[r]:
                return False
            
            l += 1
            r -= 1
        return True
