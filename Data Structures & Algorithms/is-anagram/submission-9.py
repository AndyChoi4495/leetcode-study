class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ''' using hash map to check the string s and t has same number of the char '''


        hashT = {}
        hashS = {}

        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            hashT[t[i]] = 1 + hashT.get(t[i] , 0)
            hashS[s[i]] = 1 + hashS.get(s[i] , 0)
        
        return hashT == hashS