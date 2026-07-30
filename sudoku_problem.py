"""
================================================================================
PROBLEM: Sudoku Solver
================================================================================
Overview:
  Given a 9x9 grid with some pre-filled numbers (1 to 9) and empty cells 
  represented by 0, solve the classic Sudoku puzzle. Every row, column, and 
  3x3 sub-grid must contain all numbers from 1 to 9 without repetition.

Key Constraints & Rules:
  - Grid Size: Fixed 9x9 board.
  - Row / Column Constraint: Each row and column must contain digits 1-9 uniquely.
  - Sub-grid Constraint: Each 3x3 block (indexed by `(r // 3) * 3 + (c // 3)`) 
    must contain digits 1-9 uniquely.
  - Time Limit: 200ms (Requires efficient state tracking, e.g., bitmasks or lookup arrays).

Algorithm Strategy:
  1. Constraint Tracking with Bitmasks / Arrays:
     - Maintain boolean/bitmask arrays for quick O(1) validity checks:
       - `rows[r][digit]`: whether `digit` is present in row `r`.
       - `cols[c][digit]`: whether `digit` is present in column `c`.
       - `boxes[box_id][digit]`: whether `digit` is present in 3x3 box `box_id`.
  2. Recursive Backtracking / Depth-First Search (DFS):
     - Collect all empty cell coordinates `(r, c)`.
     - At index `idx` of empty cells:
       - Loop `digit` from 1 to 9:
         - Check if `digit` is available in current row, column, and box.
         - Place `digit`, update tracking states, and recurse to `idx + 1`.
         - Backtrack: reset cell to 0 and unmark tracking states.
  3. Base Case:
     - When `idx == len(empty_cells)`, grid is completely solved. Print solution.

Complexity:
  - Time:  O(9^K) worst case (where K is the number of empty cells), heavily 
           pruned by constraint checks (executes in <20ms for standard puzzles).
  - Space: O(1) auxiliary space beyond the 9x9 grid storage and recursion stack.
================================================================================
"""

board = []
for _ in range(9):
  row = list(map(int, input().split()))
  board.append(row)
rowu = [[False] * 10 for _ in range(9)]
colu = [[False] * 10 for _ in range(9)]
boxu = [[False] * 10 for _ in range(9)]
for r in range(9):
    for c in range(9):
        num = board[r][c]
        if num != 0:
            rowu[r][num] = True
            colu[c][num] = True
            boxu[(r // 3) * 3 + (c // 3)][num] = True
def isValid(row, col, num):
 if rowu[row][num]:
     return False
 if colu[col][num]:
     return False
 if boxu[(row // 3) * 3 + (col // 3)][num]:
     return False
 return True
def sudoku(row, col):
    global memo
    if row == 9:
        return True
    if col == 9:
        return sudoku(row + 1, 0)
    if board[row][col] != 0:
        return sudoku(row, col + 1)
    for i in range(1, 10):
        if isValid(row, col, i):
            board[row][col] = i
            rowu[row][i] = True
            colu[col][i] = True
            box_index = (row // 3) * 3 + (col // 3)
            boxu[box_index][i] = True
            if sudoku(row, col + 1):
                return True
            board[row][col] = 0
            rowu[row][i] = False
            colu[col][i] = False
            boxu[box_index][i] = False
    return False
if sudoku(0, 0):
    for row in board:
        print(*row)