class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        res = 0

        for c in tokens:
            if c in "+-*/":
                b = int(stack.pop())
                a = int(stack.pop())
                if c == "+":
                    stack.append(a+b)
                elif c == "-":
                    stack.append(a-b)
                elif c == "*":
                    stack.append(a*b)
                else:
                    stack.append(a/b)
                
            else:
                stack.append(c)
        return int(stack[-1])