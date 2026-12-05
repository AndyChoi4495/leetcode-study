class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ''' 
        using hashMap to compare
        slide window 

        '''

        hash1 = {}
        hash2 = {}
        need = len(s1)
        l = 0
        for c in s1:
            hash1[c] = 1 + hash1.get(c,0)
        
        for r in range(len(s2)):
            hash2[s2[r]] = 1 + hash2.get(s2[r],0)

            if r - l + 1 == need:
                
                if hash2 == hash1:
                    return True
                else:
                    hash2[s2[l]] -= 1
                    if hash2[s2[l]] == 0:
                        del hash2[s2[l]]
                    
                    l += 1
        return False