class Solution:
    def generateParenthesis(self, n: int) -> List[str]:


        ''' 
        open and closed
        ()))((
        (())()

        '''
        res = []
        subset = ''
        def backtrack(cur, open_used, close_used):
            if len(cur) == 2 * n:
                res.append(cur)
                return

            if open_used < n:
                backtrack(cur + '(', open_used + 1, close_used)
            if open_used > close_used:
                backtrack(cur + ')', open_used, close_used + 1)

        backtrack('', 0, 0)
        return res
        