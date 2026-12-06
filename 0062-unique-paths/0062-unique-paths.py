class Solution(object):
    def uniquePaths(self, m, n):
        dp = [1] * n
        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        return dp[-1]
        # def dfs(i,j):
        #     if i==0 and j==0:
        #         return 1
        #     if i<0 or j < 0:
        #         return 0
        #     up=dfs(i-1,j)
        #     left = dfs(i,j-1)
        #     return up + left
        # return dfs(m-1,n-1)

        # def dfs(i,j):
        #     if i==m-1 and j == n-1:
        #         return 1
        #     if i >= m or j >= n:
        #         return 0
        #     return dfs(i,j+1) + dfs(i+1,j)
        # return dfs(0,0)
        