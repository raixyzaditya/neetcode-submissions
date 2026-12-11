class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        S = sum(stones)
        n = len(stones)
        def help(pos,target):
            if pos == n:
                if target == 0:
                    return True
                return False
            if (pos,target) in dp:
                return dp[(pos,target)]
            a = help(pos+1,target-stones[pos])
            b = help(pos+1,target)
            dp[(pos,target)] = a or b
            return dp[(pos,target)]
        def help2(pos,target):
            dp = [[False for _ in range(target+1)] for _ in range(n+1)]
            dp[n][0] = True
            for i in range(n-1,-1,-1):
                for j in range(target+1):
                    if (j - stones[i]) >= 0:
                        dp[i][j] = dp[i+1][j-stones[i]] or dp[i+1][j]
                    else:
                        dp[i][j] = dp[i+1][j]
            return dp[0][target]
                    
        check_val = S//2
        s1 = None
        for val in range(check_val,-1,-1):
            dp = {}
            if help2(0,val):
                s1 = val
                break
        return S - (2*s1)
        