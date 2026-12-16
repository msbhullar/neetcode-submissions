class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        ans = False
        curr= []
        visited = [[False for _ in range(len(board[0])) ]for _ in range(len(board))]

        def fun(i,j, num):
            nonlocal ans

            if  num == len(word):
                ans = True
                return 

            if not ( 0<=i<len(board) and 0<=j<len(board[0]) ):
                return 

            if visited[i][j] or board[i][j] != word[num]:
                return 

            
            curr.append(board[i][j])
            visited[i][j] = True
            fun(i+1,j, num+1)
            fun(i-1,j, num+1)
            fun(i,j+1, num+1)
            fun(i,j-1, num+1)

            curr.pop()
            visited[i][j] = False


        for i in range(len(board)):
            for j in range(len(board[0])):
                if visited[i][j] == False:
                    fun(i,j,0)
                    if ans:
                        return True



        return False

        