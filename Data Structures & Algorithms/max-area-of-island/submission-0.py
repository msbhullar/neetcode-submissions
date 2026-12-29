class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        def dfs(i,j):

            if i<0 or j<0 or i>=len(grid) or j>=len(grid[0]) or grid[i][j] != 1:
                return 0

            grid[i][j] = 0

            rows = [1,0,-1,0]
            cols = [0,1,0,-1]

            ans = 0
            for x in range(4):
                ans += dfs(i+rows[x], j+cols[x])

            return 1 + ans


        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    ans = max(ans, dfs(i,j))

        return ans 

        