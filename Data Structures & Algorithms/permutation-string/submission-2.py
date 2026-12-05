class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        ''' 
        using hashmap to store the data
        compare the data if data is not match
        return False

        '''

        cntS = {}
        need = len(s1)
        l = 0
        for c in s1:
            cntS[c] = 1 + cntS.get(c, 0)
            
        cntS2 = {}
        for r in range(len(s2)):
            cntS2[s2[r]] = 1 + cntS2.get(s2[r], 0)
            
            if r - l + 1 == need:

                if cntS2 == cntS:
                    return True
                
                cntS2[s2[l]] -= 1
                if cntS2[s2[l]] == 0:
                    del cntS2[s2[l]]
                l += 1
        return False



