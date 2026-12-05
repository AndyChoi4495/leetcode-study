class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        stack = []
        res = []

        def backtrack(open_used, close_used):
            if open_used == close_used == n:
                res.append("".join(stack))
                return
            
            if open_used < n:
                stack.append("(")
                backtrack(open_used + 1, close_used)
                stack.pop()
            if close_used < open_used:
                stack.append(")")
                backtrack(open_used, close_used + 1)
                stack.pop()
        backtrack(0, 0)
        return res
        