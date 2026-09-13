"""
Problem: 11. The two finally met [Problem ID: 9774]

Description:
Two people ('C' and 'D') are separated in an n x m grid with open spaces ('.') and 
obstacles ('#'). In each minute, both individuals can independently perform actions:
- 'C' can either stay in place or move 1 square in any of the 8 directions (including diagonals).
- 'D' can stay in place, move 1 square, or move 2 squares per minute (moving only in 
  the 4 orthogonal directions: up, down, left, right; the two steps can change direction).
  
Find the minimum time (in minutes) required for 'C' and 'D' to meet on the grid.

Input:
- First line: Two integers 'n' and 'm' (1 <= n, m <= 1000).
- Next 'n' lines: Grid of size n x m consisting of '.', '#', 'C', and 'D'.

Output:
- If unreachable: Output "NO".
- If reachable: Output "YES" on the first line, followed by the minimum time (minutes) 
  on the second line.
"""

from collections import deque
n, m = map(int, input().split())
matrix = [list(input().split()) for _ in range(n)]
distc = [[float('inf')] * m for _ in range(n)]
distd = [[float('inf')] * m for _ in range(n)]
dxc, dyc = [-1, -1, -1, 0, 0, 1, 1, 1], [-1, 0, 1, -1, 1, -1, 0, 1]
dxd, dyd = [-1, 1, 0, 0], [0, 0, -1, 1]
scx, scy, sdx, sdy = 0, 0, 0, 0
for i in range(n):
  for j in range(m):
    if matrix[i][j] == 'C':
      scx, scy = i, j
    if matrix[i][j] == 'D':
      sdx, sdy = i, j
distc[scx][scy] = 0
distd[sdx][sdy] = 0
def bfs_c():
  queue = deque([(scx, scy)])
  while queue:
    x, y = queue.popleft()
    for i in range(8):
      nx = x + dxc[i]
      ny = y + dyc[i]
      if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] != '#' and distc[nx][ny] == float('inf'):
        distc[nx][ny] = distc[x][y] + 1
        queue.append((nx, ny))
def bfs_d():
  queue = deque([(sdx, sdy)])
  while queue:
    x, y = queue.popleft()
    for i in range(4):
      nx1 = x + dxd[i]
      ny1 = y + dyd[i]
      if 0 <= nx1 < n and 0 <= ny1 < m and matrix[nx1][ny1] != '#' and distd[nx1][ny1] == float('inf'):
        distd[nx1][ny1] = distd[x][y] + 1
        queue.append((nx1, ny1))
        for i in range(4):
          nx2 = nx1 + dxd[i]
          ny2 = ny1 + dyd[i]
          if 0 <= nx2 < n and 0 <= ny2 < m and matrix[nx2][ny2] != '#' and distd[nx2][ny2] == float('inf'):
            distd[nx2][ny2] = distd[x][y] + 1
            queue.append((nx2, ny2))
bfs_d()
bfs_c()
answer = float('inf')
for i in range(n):
  for j in range(m):
    if distc[i][j] != float('inf') and distd[i][j] != float('inf'):
      time = max(distc[i][j], distd[i][j])
      answer = min(answer, time)
if answer == float('inf'):
  print("NO")
else:
  print("YES")
  print(answer)