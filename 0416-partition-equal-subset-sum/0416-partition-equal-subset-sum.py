class Solution(object):
    def canPartition(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        l=sum(nums)
        n=len(nums)
        if l % 2 != 0:
            return False
        else:
            target = l//2
            dp=[[-1]*(target+1) for _ in range(n)]
            def dfs(i,target):
                if target==0:
                    return True
                if i==0:
                    return nums[0]==target
                if dp[i][target] != -1:
                    return dp[i][target]
                not_take=dfs(i-1,target)
                take=False
                if nums[i] <= target:
                    take=dfs(i-1,target-nums[i])
                dp[i][target]= not_take or take
                return dp[i][target]
            return dfs(n-1,target)
        