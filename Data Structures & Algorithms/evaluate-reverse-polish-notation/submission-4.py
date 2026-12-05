class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
    

        for c in tokens:
            if c == "+":
                temp1 = int(stack.pop())
                temp2 = int(stack.pop())
                res = temp1 + temp2
                stack.append(res)

            elif c == "/":
                temp1 = int(stack.pop())
                temp2 = int(stack.pop())
                res = temp2 / temp1
                stack.append(res)
            elif c == "*":
                temp1 = int(stack.pop())
                temp2 = int(stack.pop())
                res = temp1 * temp2
                stack.append(res)
            elif c == "-":
                temp1 = int(stack.pop())
                temp2 = int(stack.pop())
                res = temp2 - temp1
                stack.append(res)
            else:
                stack.append(c)

        return int(stack[-1])