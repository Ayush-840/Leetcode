class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        rows=len(grid)
        cols=len(grid[0])
        grid_copy=deepcopy(grid)
        frsh_cnt=0
        queue=deque()

        for r in range(rows):
            for c in range(cols):
                if grid_copy[r][c]==2:
                    queue.append((r,c))
                elif grid_copy[r][c]==1:
                    frsh_cnt +=1
        minute=0
        while queue and frsh_cnt > 0:
            minute +=1
            total_rotten=len(queue)
            for _ in range(total_rotten):
                i,j=queue.popleft()
                for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    new_i = i+dx
                    new_j = j + dy

                    if new_i < 0 or new_j < 0 or new_i==rows or new_j==cols:
                        continue
                    if grid_copy[new_i][new_j]==0 or grid_copy[new_i][new_j]==2:
                        continue
                    if grid_copy[new_i][new_j]==1:
                        grid_copy[new_i][new_j]=2
                        frsh_cnt -= 1
                        queue.append((new_i,new_j))
        if frsh_cnt > 0:
            return -1
        
        return minute



                    
