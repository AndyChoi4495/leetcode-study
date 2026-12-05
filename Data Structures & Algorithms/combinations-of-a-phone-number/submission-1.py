class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        ''' 

        1 is zero
        7 and 9 has 4 char
        left ones are 3 char
        '''
        hashMap = {'1': '' , '2' : 'abc', '3': 'def',
         '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs',
          '8': 'tuv', '9' : 'wxyz', '0': '+'}

        res = []
        if not digits:
            return res
        def dfs(i, cur_string):
            
            if len(cur_string) == len(digits):
                res.append(cur_string)
                return
            
            for c in hashMap[digits[i]]:
                if len(cur_string) < len(digits):
                    
                    dfs(i+1, cur_string + c)
                    cur_string[:-1]
        dfs(0, '')
        return res
            


