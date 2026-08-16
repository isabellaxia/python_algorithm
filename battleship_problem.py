"""
Problem: 15. Battleship (Grid Validation & Connected Components)
----------------------------------------------------------------
Goal:
    Determine if the board contains valid, non-overlapping rectangular ships.
    - If valid, output: "There are S ships." (where S is the total ship count).
    - If invalid (ships touch or form non-rectangular shapes), output: "Bad placement."

Key Observation / Validation Rule:
    A board configuration is valid IF AND ONLY IF no 2x2 subgrid contains exactly 
    3 '#' cells. 
    - 3 '#' cells in a 2x2 block implies an 'L' shape or two ships touching diagonally/orthogonally,
      which violates the rule that all ships are non-touching rectangles.

Approach:
    1. Check every 2x2 square in the grid:
       - Count the number of '#' characters in the 2x2 block.
       - If any 2x2 block contains exactly 3 '#', output "Bad placement."
    2. If all 2x2 subgrids are valid, count the total number of ships S:
       - Since ships cannot touch, a top-left corner of a ship '#' can be uniquely identified.
       - A cell (r, c) is the top-left corner of a ship if grid[r][c] == '#' AND
         grid[r-1][c] != '#' AND grid[r][c-1] != '#'.
    3. Output "There are S ships."

Complexity:
    - Time Complexity: O(R * C) — single pass over the grid to check 2x2 blocks and count corners.
    - Space Complexity: O(R * C) — to store the grid.
"""

from collections import deque
r, c = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(r)]
visited = [[False] * c for _ in range(r)]
dx = [-1, 1, 0, 0, -1, 1, -1, 1]
dy = [0, 0, -1, 1, -1, 1, 1, -1]
def bfs(x, y):
  queue = deque([(x, y)])
  visited[x][y] = True
  minx, maxx = x, x
  miny, maxy = y, y 
  count = 0
  while queue:
    cx, cy = queue.popleft()
    count += 1
    minx = min(minx, cx)
    maxx = max(maxx, cx)
    miny = min(miny, cy)
    maxy = max(maxy, cy)
    for i in range(8):
      nx, ny = cx + dx[i], cy + dy[i]
      if 0 <= nx < r and 0 <= ny < c and visited[nx][ny] == False and matrix[nx][ny] == '#':
        visited[nx][ny] = True 
        queue.append((nx, ny))
  expectedarea = (maxx - minx + 1) * (maxy - miny + 1)
  if count != expectedarea:
    return -1
  return 1
ships = 0
badplacement = False 
for i in range(r):
  for j in range(c):
    if matrix[i][j] == '#' and not visited[i][j]:
      result = bfs(i, j)
      if result == -1:
        badplacement = True 
        break
      ships += result 
  if badplacement:
    break 
if badplacement:
  print("Bad placement.")
else:
  print(f"There are {ships} ships.")