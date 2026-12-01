class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        
        nums.sort()
        n,offset = len(nums),1
        dp = [[0 for _ in range(n+1)] for _ in range(n+1)]
        for i in range(n-1,-1,-1):
            for j in range(i-1,-2,-1):
                if j == -1 or nums[i] % nums[j] == 0:
                    dp[i][j+offset] = max(1 + dp[i+1][i+offset],dp[i+1][j+offset])
                else:
                    dp[i][j+offset] = dp[i+1][j+offset]
        ans = []
        i,j = 0,-1
        while i < n:
            if (j == -1 or nums[i] % nums[j] == 0) and (1 + dp[i+1][i+offset] >= dp[i+1][j+offset]):
                ans.append(nums[i])
                j = i
            i += 1
        return ans

        # def f(i,last_picked_idx):
        #     if i == n:
        #         return 0
        #     if (i,last_picked_idx) in dp:
        #         return dp[(i,last_picked_idx)]
        #     if last_picked_idx == -1 or nums[i] % nums[last_picked_idx] == 0:
        #         dp[(i,last_picked_idx)] = max(1 + f(i+1,i),f(i+1,last_picked_idx))
        #     else:
        #         dp[(i,last_picked_idx)] = f(i+1,last_picked_idx)
        #     return dp[(i,last_picked_idx)]
        # a = f(0,-1)
        

        