class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0

        counts = {}
        length = 0

        for r in range(len(s)):

            counts[s[r]] = 1 + counts.get(s[r], 0)

            while (r - l + 1) - max(counts.values()) > k:
                counts[s[l]] -= 1
                l += 1

            length = max(length, r - l + 1)
        return length
            
        



            
