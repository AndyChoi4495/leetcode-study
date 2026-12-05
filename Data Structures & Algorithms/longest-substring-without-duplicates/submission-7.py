class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # sliding window, but using two pointer to store the length of the substring

        l = 0
        cnt = set()
        res = 0
        for r in range(len(s)):
            while s[r] in cnt:
                cnt.remove(s[l])
                l += 1
            if s[r] not in cnt:
                cnt.add(s[r])
                res = max(res, r - l + 1)
        return res
