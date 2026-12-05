class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashs= {}
        hasht= {}

        for c in s:
            if c not in hashs:
                hashs[c] = 1
            else:
                hashs[c] += 1
        for c in t:
            if c not in hasht:
                hasht[c] = 1
            else:
                hasht[c] += 1
        if hasht == hashs:
            return True
        return False                 