class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        ans = []
        board = [["."]*n for _ in range(n)]


        def valid(i,j):

            for x in range(i):
                if board[x][j] == 'Q':
                    return False

            x = i-1
            y = j-1
            while x>=0 and y>=0:
                if board[x][y] == 'Q':
                    return False
                x -=1
                y -=1

            x = i-1
            y = j+1
            while x>=0 and y<n:
                if board[x][y] == 'Q':
                    return False
                x -=1
                y +=1

            return True


        def fun(i):

            if i >= n:
                ans.append(["".join(_) for _ in board])
                return 

            for j in range(n):

                if valid(i,j):
                    board[i][j] = "Q"
                    fun(i+1)
                    board[i][j] = "."

            return

        fun(0)
        return ans 


            



        