class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit,minimum = 0,prices[0]
        n = len(prices)
        for i in range(1,n):
            p_for_day = prices[i] - minimum
            profit = max(p_for_day,profit)
            minimum = min(minimum,prices[i])
        return profit
        
        