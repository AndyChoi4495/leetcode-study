class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        hashS = {}
        hashT = {}

        if len(s) != len(t):
            return False
        
        for c in range(len(s)):
            hashS[s[c]] =  1 + hashS.get(s[c], 0)
            hashT[t[c]] =  1 + hashT.get(t[c], 0)

        return hashS == hashT 
