class Solution:
    def climbStairs(self, n: int) -> int:
        cur_step, prev_step = 1 , 1
        for i in range(n-1):
            temp = cur_step
            cur_step = cur_step + prev_step
            prev_step = temp
        return cur_step