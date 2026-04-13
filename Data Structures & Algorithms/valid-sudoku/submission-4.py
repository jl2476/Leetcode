class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # corresponds to the rows, cols, boxes and the numbers in those structures
        rows: List[List[bool]] = [[False] * 9 for _ in range(9)] 
        cols: List[List[bool]] = [[False] * 9 for _ in range(9)] 
        boxes: List[List[bool]] = [[False] * 9 for _ in range(9)] 

        for row in range(9):
            for col in range(9):
                cell = board[row][col]
                if cell != '.': # then it is a digit
                    boxIdx = (row // 3) * 3 + (col // 3) # 3 + 2 = boxIdx = 5

                    num = ord(board[row][col]) - ord('1')   

                    # check if the structures have dupe #s
                    if rows[row][num] or cols[col][num] or boxes[boxIdx][num]:
                        return False
                    
                    rows[row][num] = cols[col][num] = boxes[boxIdx][num] = True
        

        return True
                     




                

