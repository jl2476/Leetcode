class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # keeps track of filled in numbers for rows, cols and boxes 
        rows = [[False] * 9 for _ in range(9)] # row #, num
        cols = [[False] * 9 for _ in range(9)] # col #, num 
        boxes = [[False] * 9 for _ in range(9)] # box #, num 

        for row in range(9): # the rows
            for col in range(9):
                if board[row][col] != '.': # a digit
                    # calculate which box we're referring to based on row, col on the board
                    boxIndex = (row // 3) * 3 + (col // 3)
                    num = ord(board[row][col]) - ord('1')
                    # found an occurence for num in the row, col or box already 
                    if rows[row][num] or cols[col][num] or boxes[boxIndex][num]:
                        return False
                    
                    rows[row][num] = cols[col][num] = boxes[boxIndex][num] = True
                

        return True
                    

