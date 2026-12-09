class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        dp = {}
        c = [0] + sorted(cuts) + [n]
        m = len(c)
        dp = [[0 for _ in range(m+1)]for _ in range(m+1)]
        for i in range(m-1,-1,-1):
            for j in range(m):
                if j - i <= 1:
                    dp[i][j] = 0
                else:
                    best = float('inf')
                    for k in range(i+1,j):
                        best = min(best,dp[i][k]+dp[k][j])
                    dp[i][j] = c[j]-c[i] + best
        return dp[0][m-1]