"""
Problem: 13. KFC date (Multi-source Grid BFS)
---------------------------------------------
Goal:
    Find a KFC location 'F' on an n x m grid that minimizes the sum of shortest 
    grid distances from your house '@' and your friend's house '&'. 
    If no reachable KFC exists for both people, return "Meeting cancelled".

Approach:
    1. Run a Breadth-First Search (BFS) starting from '@' to compute the shortest
       distance from your house to every accessible cell on the grid.
    2. Run a second BFS starting from '&' to compute the shortest distance from 
       your friend's house to every accessible cell on the grid.
    3. Iterate through all 'F' cells in the grid. If an 'F' cell is reachable by 
       both people, calculate the total distance: dist1[r][c] + dist2[r][c].
    4. Find and output the minimum total distance across all accessible KFCs.

Complexity:
    - Time Complexity: O(n * m) — two 2D grid BFS traversals visit each cell at most once.
    - Space Complexity: O(n * m) — storing distance 2D arrays and the BFS queue.
"""

from collections import deque
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

def bfs(sx, sy):
  queue = deque([(sx, sy, 0)])
  dist = {}
  dist[(sx, sy)] = 0
  while queue:
    x, y, steps = queue.popleft()
    for i in range(4):
      nx = x + dx[i]
      ny = y + dy[i]
      if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] != '#' and (nx, ny) not in dist:
        dist[(nx, ny)] = steps + 1
        queue.append((nx, ny, steps + 1))
  return dist 
start = []
for i in range(n):
  for j in range(m):
    if matrix[i][j] == '@' or matrix[i][j] == '&':
      start.append((i, j))
dist1 = bfs(start[0][0], start[0][1])
dist2 = bfs(start[1][0], start[1][1])
ans = float('inf')
for i in range(n):
  for j in range(m):
    if matrix[i][j] == 'F' and (i, j) in dist1 and (i, j) in dist2:
      ans = min(ans, dist1[(i, j)] + dist2[(i, j)])
if ans == float('inf'):
  print("Meeting cancelled")
else:
  print(ans)