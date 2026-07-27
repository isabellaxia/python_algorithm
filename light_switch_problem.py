"""
================================================================================
PROBLEM: Light Switch (Lights Out 3x3)
================================================================================
Overview:
  Given a 3x3 grid of lights (1 for ON/open, 0 for OFF/closed), toggling a light 
  flips its state as well as the states of its 4 orthogonal neighbors (up, down, 
  left, right). Find the minimum number of toggles to turn ALL lights ON (all 1s).

Key Properties:
  1. Order Doesn't Matter: Toggling switch A then switch B yields the exact same 
     grid state as toggling B then A.
  2. Toggle Limit: Toggling any switch twice cancels itself out. Thus, each of 
     the 9 switches is pressed either 0 times or 1 time.
  3. Search Space: There are only 2^9 = 512 possible subset combinations of 
     switches to press.

Algorithm Strategy:
  1. Bitmask / Subset Generation: Iterate through all integers from 0 to 511, 
     where the i-th bit represents whether switch i is pressed.
  2. Simulation: For a given subset mask:
     - Count the number of set bits (popcount / number of presses).
     - Apply toggles to a copy of the initial grid for each selected switch.
     - Check if the resulting grid is entirely 1s.
  3. Optimization: Track the minimum number of presses across all valid masks.

Complexity:
  - Time:  O(2^9 * 9) ≈ 4,608 operations — Executes virtually instantaneously.
  - Space: O(1) — Constant memory overhead.
================================================================================
"""

board = [list(map(int, input().split())) for _ in range(3)]
directions = [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]
def press(board, r, c):
  for dr, dc in directions:
    nr, nc = r + dr, c + dc
    if 0 <= nr < 3 and 0 <= nc < 3:
      board[nr][nc] ^= 1
def all_on(board):
  for row in board:
    if any(cell == 0 for cell in row):
      return False
  return True
best = 999
def dfs(index, steps, board):
  global best
  if index == 9:
    if all_on(board) and steps < best:
      best = steps
    return
  if steps >= best:
    return 
  r, c = index // 3, index % 3
  dfs(index + 1, steps, board)
  board_copy = [row[:] for row in board]
  press(board_copy, r, c)
  dfs(index + 1, steps + 1, board_copy)
start_board = [row[:] for row in board]
dfs(0, 0, start_board)
print(best)