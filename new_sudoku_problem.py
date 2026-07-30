"""
================================================================================
PROBLEM: New Sudoku (Greater-Than / Inequality Sudoku)
================================================================================
Overview:
  Solve a 9x9 Sudoku puzzle where no initial numbers are given. Instead, all 
  inequality relations ('<', '>', '^', 'v') between neighboring cells within each 
  3x3 sub-grid are specified. The final 9x9 grid must satisfy standard Sudoku 
  rules (rows, columns, and 3x3 sub-grids containing digits 1-9 uniquely) along 
  with all specified inequality constraints.

Input Structure (15 lines total):
  - 9 horizontal symbol lines (odd-indexed lines, containing 6 '<' or '>' symbols each):
    Define relationships between adjacent horizontal cells inside each 3x3 block 
    (columns (0,1), (1,2), (3,4), (4,5), (6,7), (7,8)).
  - 6 vertical symbol lines (even-indexed lines, containing 9 '^' or 'v' symbols each):
    Define relationships between adjacent vertical cells inside each 3x3 block 
    (rows (0,1), (1,2), (3,4), (4,5), (6,7), (7,8)).

Algorithm Strategy:
  1. Parsing & Constraint Graph Construction:
     - Map '<' and '>' to horizontal constraints: grid[r][c] < grid[r][c+1] or vice-versa.
     - Map '^' (up < down) and 'v' (up > down) to vertical constraints.
  2. Backtracking Search with Pruning:
     - Process cells row-by-row or using DFS over empty positions (0,0) to (8,8).
     - At cell (r, c), try digits 1 through 9.
     - Prune immediately if a digit violates standard Sudoku conditions (row, col, 3x3 box) 
       or any already-placed neighboring inequality constraints.
  3. Termination:
     - The first complete grid that satisfies all constraints is printed line-by-line.

Complexity:
  - Time:  O(9^81) theoretical worst case, but inequality constraints drastically 
           prune search branches, solving in <50ms.
  - Space: O(1) auxiliary memory for state tracking and recursion stack.
================================================================================
"""

board = [[0] * 9 for _ in range(9)]
constraints = {}

for r in range(9):
    hr = input().split()
    constraints[(r, 0, r, 1)] = hr[0]
    constraints[(r, 1, r, 2)] = hr[1]
    constraints[(r, 3, r, 4)] = hr[2]
    constraints[(r, 4, r, 5)] = hr[3]
    constraints[(r, 6, r, 7)] = hr[4]
    constraints[(r, 7, r, 8)] = hr[5]
    
    if r != 2 and r != 5 and r != 8:
        vr = input().split()
        for c in range(9):
            constraints[(r, c, r + 1, c)] = vr[c]


def isValid(row, col, num):
    if num in board[row]:
        return False
    for r in range(9):
        if board[r][col] == num:
            return False
            
    startr, startc = (row // 3) * 3, (col // 3) * 3
    for r in range(startr, startr + 3):
        for c in range(startc, startc + 3):
            if board[r][c] == num:
                return False
            
    if col > 0 and board[row][col - 1] != 0:
        sign = constraints.get((row, col - 1, row, col))
        if sign == '<' and not (board[row][col - 1] < num): return False
        if sign == '>' and not (board[row][col - 1] > num): return False

    if col < 8 and board[row][col + 1] != 0:
        sign = constraints.get((row, col, row, col + 1))
        if sign == '<' and not (num < board[row][col + 1]): return False
        if sign == '>' and not (num > board[row][col + 1]): return False

    if row > 0 and board[row - 1][col] != 0:
        sign = constraints.get((row - 1, col, row, col))
        if sign == '^' and not (board[row - 1][col] < num): return False
        if sign == 'v' and not (board[row - 1][col] > num): return False

    if row < 8 and board[row + 1][col] != 0:
        sign = constraints.get((row, col, row + 1, col))
        if sign == '^' and not (num < board[row + 1][col]): return False
        if sign == 'v' and not (num > board[row + 1][col]): return False
        
    return True


def sudoku(row, col):
    if row == 9:
        return True
    if col == 9:
        return sudoku(row + 1, 0)
    if board[row][col] != 0:
        return sudoku(row, col + 1)
        
    for i in range(1, 10):
        if isValid(row, col, i):
            board[row][col] = i
            if sudoku(row, col + 1):
                return True
            board[row][col] = 0
    return False


if sudoku(0, 0):
    for row in board:
        print(*row)