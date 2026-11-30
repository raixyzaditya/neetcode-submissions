class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        prev = [0]*2
        prev2 = [0]*2
        for i in range(n-1,-1,-1):
            curr = [0]*2
            for j in range(2):
                if j == 0:
                    curr[j] = max(-prices[i]+prev[1],prev[0])
                else:
                    if (i+2) <=n:
                        a = prices[i] + prev2[0]
                    else:
                        a = prices[i]
                    curr[j] = max(a,prev[1])
            prev2 = prev
            prev = curr
        return prev[0]
        