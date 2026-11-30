class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)
        hold = float('-inf')  
        sold = 0
        rest = 0

        for price in prices:
            prev_hold = hold
            prev_sold = sold
            prev_rest = rest

            # 어제 샀거나 어제 쉬고 오늘 사는 경우
            hold = max(prev_hold, prev_rest - price)
            # 오늘 판경우
            sold = prev_hold + price

            # 어제팔고 오늘 쉬고, 어제 쉬고 + 오늘쉬고, 
            rest = max(prev_sold, prev_rest)
        
        return max(rest, sold)






