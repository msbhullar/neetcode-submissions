class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows = [1,0,-1,0]
        cols = [0,1,0,-1]

        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 2:
                    q.append([i,j])

        ans = -1
        while (q):

            n = len(q)
            ans +=1
            for _ in range(n):

                i,j = q.popleft()
                for x in range(4):
                    new_i = i + rows[x]
                    new_j = j + cols[x]

                    if 0 <= new_i < len(grid) and 0<= new_j < len(grid[0]) and grid[new_i][new_j] == 1:
                        grid[new_i][new_j] = 2
                        q.append([new_i, new_j])

            


        for i in grid:
            for j in i:
                if j==1:
                    return -1

        return max(0,ans)



        