class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        l = 0

        count1 = {}
        if len(s) < len(t):
            return ""
        for c in t:
            count1[c] = 1 + count1.get(c, 0)
        resLen = float('inf')
        res = [-1 , -1]
        need = len(count1)
        have = 0
        count2 = {}
        for r in range(len(s)):
            
            count2[s[r]] = 1 + count2.get(s[r], 0)
            
            if s[r] in count1 and count2[s[r]] == count1.get(s[r], 0):
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = (r - l + 1)

                count2[s[l]] -= 1
                
                if s[l] in count1 and count2[s[l]] < count1[s[l]]:
                    have -= 1
                l += 1
        l , r = res
        return s[l:r+1]




