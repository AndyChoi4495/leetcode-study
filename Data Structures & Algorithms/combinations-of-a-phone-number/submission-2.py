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
        word = ''
        def dfs(i):
            nonlocal word
            if len(word) == len(digits):
                res.append(word)
                return
            if i > len(digits) - 1:
                return
            for n in hashMap[digits[i]]:
                word += n
                dfs(i+1)
                word = word[:-1]
        dfs(0)
        return res
                
