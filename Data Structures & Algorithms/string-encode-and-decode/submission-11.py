class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for s in strs:
            string += str(len(s)) + "#" + s
        return string
    def decode(self, s: str) -> List[str]:
        # 5#Hello

        l = 0
        res = []
        while l < len(s):
            r = l
            while s[r] != "#":
                r += 1
            length = int(s[l:r])
            l = r + 1
            r = l + length
            string = s[l:r]
            res.append(string)
            l = r
        
        return res




