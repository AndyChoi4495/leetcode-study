class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += str(len(s)) + "#" + s
        return res
    def decode(self, s: str) -> List[str]:
        l = 0
        r = 0
        # 5#hello5#hello
        res = []
        while r < len(s):
            
            while s[r] != "#":
                r += 1

            length = int(s[l:r])
            l = r + 1
            r = l + length 
            word = s[l:r]
            res.append(word)
            l = r
        
        return res


        
