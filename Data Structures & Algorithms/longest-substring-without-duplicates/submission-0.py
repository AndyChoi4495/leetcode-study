class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        cnt = 0
        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[l])
                l+=1
            window.add(s[right])
            cnt = max(cnt , right - l +1)
        return cnt
            

            
        