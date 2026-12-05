class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        stack = []

        def dfs(opened, closed):
            if len(stack) == n * 2:
                res.append("".join(stack))
                return
            if opened < n:
                stack.append("(")
                dfs(opened+1, closed)
                stack.pop()
            if opened > closed:
                stack.append(")")
                dfs(opened, closed+1)
                stack.pop()
        dfs(0,0)
        return res