class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0
        
        chk = set()
        l = 0
        for c in s:
            while c in chk:
               
                chk.remove(s[l])
                l += 1
            chk.add(c)
            longest = max(longest, len(chk))
        return longest


        