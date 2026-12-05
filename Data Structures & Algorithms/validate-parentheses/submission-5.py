class Solution:
    def isValid(self, s: str) -> bool:

        openToC = { ")" : "(" , "]" : "[" , "}" : "{"}


        stack = []

        for c in s:
            if c in openToC:
                if stack and stack[-1] == openToC[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False                
        