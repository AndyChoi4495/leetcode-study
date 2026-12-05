class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for c in tokens:
            if c in "+*-/":
                second = int(stack.pop())
                first = int(stack.pop())
                if c == "+":
                    stack.append(first + second)
                elif c == "-":
                    stack.append(first - second)
                elif c == "*":
                    stack.append(first * second)
                else:
                    stack.append(int(first / second))  
            else:
                stack.append(c)
        return int(stack[-1])