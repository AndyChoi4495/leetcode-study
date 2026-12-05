class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        window = {}

        l = 0
        res = [-1, -1]
        maxLen = 0
        maxF = 0
        for r in range(len(s)):
            
            window[s[r]] = 1 + window.get(s[r], 0)
            maxF = max(maxF, window[s[r]] )
            while (r - l + 1) - maxF > k:
                window[s[l]] -= 1
                l += 1

            maxLen = max(maxLen, r - l + 1)
        return maxLen

        