class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        dp = [[-1] * n for _ in range(m)]
        def dfs(i, j):
            if i >= m or j >= n:
                return 0
            if obstacleGrid[i][j] == 1:
                return 0
            if i == m-1 and j == n-1:
                return 1
            if dp[i][j] != -1:
                return dp[i][j]
            right = dfs(i, j+1)
            down = dfs(i+1, j)

            dp[i][j] = right + down
            return dp[i][j]
        return dfs(0, 0)
        # if obstacleGrid[i][j]==1:
        #     return 0

        # for i in range(m):
        #     for j in range(n):
        #         if obstacleGrid[i][j]==1:
        #             return 0
        #         dp[i][j]=dp[i-1][j]+dp[i][j-1]
        # return dp[m-1][n-1]

        