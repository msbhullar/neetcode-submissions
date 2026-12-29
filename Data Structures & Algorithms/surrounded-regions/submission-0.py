class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows = [1,0,-1,0]
        cols = [0,-1,0,1]

        def dfs(i,j):

            if i<0 or j<0 or i>= len(board) or j>= len(board[0]) or board[i][j] != 'O':
                return 

            board[i][j] = 'Z'

            for x in range(4):
                dfs(i+rows[x], j+cols[x])


        for i in range(len(board)):
            dfs(i,0)
            dfs(i,len(board[0])-1)

        for j in range(len(board[0])):
            dfs(0,j)
            dfs(len(board)-1,j)

        

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'Z':
                    board[i][j] = 'O'
                else:
                    board[i][j] = 'X'

        return 




            
             
        