class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        visited = [[False for _ in range(len(board[0])) ]for _ in range(len(board))]

        def fun(i,j, num):

            if  num == len(word):
                return True

            if not ( 0<=i<len(board) and 0<=j<len(board[0]) ):
                return False

            if visited[i][j] or board[i][j] != word[num]:
                return False

            
            visited[i][j] = True
            ans = fun(i+1,j, num+1) or fun(i-1,j, num+1) or fun(i,j+1, num+1) or fun(i,j-1, num+1)
            visited[i][j] = False
            return ans


        for i in range(len(board)):
            for j in range(len(board[0])):
                if visited[i][j] == False:
                    if fun(i,j,0):
                        return True



        return False

        