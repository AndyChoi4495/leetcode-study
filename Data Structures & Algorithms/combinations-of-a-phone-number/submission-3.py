class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        ''' 

        1 is zero
        7 and 9 has 4 char
        left ones are 3 char
        '''
        digitToChar = {'1': '' , '2' : 'abc', '3': 'def',
         '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs',
          '8': 'tuv', '9' : 'wxyz', '0': '+'}
        res = []
        sub = []
        def dfs(i):
            if len(sub) == len(digits):
               res.append("".join(sub))
               return
            current_digit = digits[i]  
            letters = digitToChar[current_digit]
            for c in letters:
                sub.append(c)
                dfs(i+1)
                sub.pop()
            
        dfs(0)
        return res if len(digits) > 0 else []


                
