class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        ''' 
        using hashmap to count the characters
        compare the number of the char and max different is k
        k = 2
        XYYX => XXXX or YYYY
        XYZY => YYYY 
        '''

        cnt = {}
        l = 0
        res = 0

        for r in range(len(s)):
            cnt[s[r]] = 1 + cnt.get(s[r], 0)

            if (r - l + 1) - max(cnt.values()) <= k:
                res = max(res, r - l + 1)
                
            else:
                cnt[s[l]] -= 1
                l += 1
        return res

