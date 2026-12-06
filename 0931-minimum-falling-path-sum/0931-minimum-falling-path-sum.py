class Solution(object):
    def minFallingPathSum(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: int
        """
        m=len(matrix)
        n=len(matrix[0])
        dp=[[None]*n for _ in range(m)]
        def dfs(i,j):
            if i == m-1:
                return matrix[i][j]
            if dp[i][j] != None:
                return dp[i][j]
            
            down=dfs(i+1,j)
            left=float('inf')
            right=float('inf')
            if j > 0:
                left=dfs(i+1,j-1)
            if j < n-1:
                right = dfs(i+1,j+1)
            dp[i][j] = matrix[i][j] + min(down,left,right)

            return dp[i][j]
        ans = float('inf')
        for j in range(n):
            ans= min(ans,dfs(0,j))
        return ans