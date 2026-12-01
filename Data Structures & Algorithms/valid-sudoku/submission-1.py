class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:


        def duplicate(arr):
            print (arr)
            my_set = set()
            for i in arr:
                if i != ".":
                    if i in my_set:
                        return True
                    else:
                        my_set.add(i)
            return False

        
        #check rows
        #print("Rows")
        for i in range(9):
            if duplicate(board[i][:]):
                return False

        #check cols
        print("Cols")
        for i in range(9):
                arr = [ row[i] for row in board]
                if duplicate(arr):
                    return False

        #Check 3x3 box
        #print("Boxes")
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):

                arr = [ board[curr_i][curr_j]
                    for curr_i in range(i, i+3)
                    for curr_j in range(j, j+3)
                    ]
                    
                if duplicate(arr):
                    return False

        return True



        