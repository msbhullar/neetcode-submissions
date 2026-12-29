class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==0:
                    q.append([i,j])

        print (q)
        min_dis = 1
        while q:

            n = len(q)
            for i in range(n):
                row,col = q.popleft()

                if row<0 or col<0 or row>=len(grid) or col>=len(grid[0]):
                    continue
                
                rowindx = [1,0,-1,0]
                colindx = [0,1,0,-1]

                for x in range(4):
                    new_row = row+rowindx[x]
                    new_col = col+colindx[x]
                    if new_row<0 or new_col<0 or new_row>=len(grid) or new_col>=len(grid[0]):
                        continue
                    if grid[new_row][new_col] != 2147483647:
                        continue
                    grid[new_row][new_col] = min_dis
                    q.append([row+rowindx[x], col+colindx[x]])

            min_dis +=1




        