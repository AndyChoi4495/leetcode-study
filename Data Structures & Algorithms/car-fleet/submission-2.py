class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        

        # target - curPosition / speed => required time

        ''' 
        1, 4.     -> 10 - 1 = 9 /3 => 3
                    -> 10 -4 / 2 => 3
        3   2. 

        4, 1, 0, 7
        '''
        
        stack = []
        pair = [(p , s) for p, s in zip(position, speed) ]

        pair.sort(reverse=True)

        for p, s in pair:
            stack.append((target - p) / s)
            while len(stack) >= 2 and stack[-2] >= stack[-1]:
                stack.pop()
        return len(stack)