class Solution(object):
    def minPathSum(self, grid):
        m, n = len(grid), len(grid[0])
        dp = [[-1]*n for _ in range(m)]
        
        def dfs(i, j):
            if i >= m or j >= n:
                return float('inf')
            if i == m-1 and j == n-1:
                return grid[i][j]
            
            if dp[i][j] != -1:
                return dp[i][j]
            right = dfs(i, j+1)
            down = dfs(i+1, j)
            
            dp[i][j]= grid[i][j] + min(right, down)
            return dp[i][j]
        
        return dfs(0, 0)
