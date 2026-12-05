class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ''' 
        [(38,1),  (36,3)]
        1 - 0 = 1
        3 - 2 = 1
        [1, 0 , 1 ]
        30, 0 
        38, 1
        30, 2
        36, 3
        
        '''
        stack = []
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                temp, index = stack.pop()
                res[index] = i - index
            stack.append((t, i))

        return res

        