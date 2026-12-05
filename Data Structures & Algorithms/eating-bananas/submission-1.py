class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        ''' 
        l = 0
        r = max
        h = 9 hrs
        1 4 3 2
        
        1 => 1, 4 , 3, 2 =>10 hrs
        2 => 1, 2, 2 ,1 => 6 hrs 
        3 => 1, 1, 1, 1 => 4 hrs

        '''
        
        l = 1
        r = max(piles)
        res = r

        while l <= r:
            m = (l + r) // 2
            hours = 0
            for p in piles:
                hours += math.ceil(p / m)
            if hours <= h:
                r = m - 1
                res = m
            else:
                l = m + 1
            
            
        return res
