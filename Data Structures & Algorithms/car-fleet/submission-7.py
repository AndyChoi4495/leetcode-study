class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        position 1 , speed 3. target = 10 
        10 - 1 = 9 // 3 -> 3 hour need to reach the goal
        p 4 s 2
        
        
        '''

        pair = [(p, s) for p, s in zip(position, speed)]

        pair.sort(reverse=True)
        stack = []

        for p, s in pair:
            stack.append((target - p) / s)

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)

