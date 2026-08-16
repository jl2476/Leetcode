class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = [[False] * 9 for _ in range(9)]
        cols = [[False] * 9 for _ in range(9)]
        boxes = [[False] * 9 for _ in range(9)]

        for i in range(9): # rows
            for j in range(9): # cols

                if board[i][j] == ".":
                    continue

                # keep track if the integer appears in the rows, cols or boxes
                value_at_cell = int(board[i][j]) - 1

                if rows[i][value_at_cell]: # if already true then the value at the cell has already appeared and there are duplicates
                    return False
                
                # boxes range from 0 - 8
                # note that i and j are 0-indexed.
                box_num = (i // 3) * 3 + (j // 3)

                if rows[i][value_at_cell] or cols[j][value_at_cell] or boxes[box_num][value_at_cell]:
                    return False
                

                rows[i][value_at_cell] = True
                cols[j][value_at_cell] = True
                boxes[box_num][value_at_cell] = True

        return True
                




                

                

