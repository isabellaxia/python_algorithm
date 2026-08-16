"""
Problem: 5. The shortest path of the maze (2D Grid Shortest Path BFS)
---------------------------------------------------------------------
Goal:
    Find the minimum number of steps to reach goal 'G' from starting position 'S' 
    in an n x m grid composed of passable '.' and wall '#' characters.

Movement Rules:
    - Moves can be made in 4 orthogonal directions: Up, Down, Left, Right.
    - Each step moves 1 unit distance.

Approach:
    1. Locate starting coordinates of 'S' and goal coordinates of 'G' on the grid.
    2. Perform Breadth-First Search (BFS) starting from 'S' with distance 0.
    3. Maintain a queue storing (row, col, distance) and a 2D visited array to avoid 
       re-visiting grid cells.
    4. Explore 4-directional neighbors; for each valid neighbor (within bounds, 
       not '#', and unvisited), mark as visited and push to the queue with distance + 1.
    5. Return the distance as soon as cell 'G' is dequeued/reached.

Complexity:
    - Time Complexity: O(n * m) — each grid cell is processed at most once.
    - Space Complexity: O(n * m) — for the visited tracking array and BFS queue.
"""

from collections import deque
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
dx = [1, -1, 0, 0]
dy = [0, 0, -1, 1]
visited = [[False] * m for _ in range(n)]
def bfs(sx, sy):
  queue = deque([(sx, sy, 0)])
  visited[sx][sy] = True 
  while queue:
    cx, cy, steps = queue.popleft()
    if cx == gx and cy == gy:
      print(steps)
      return
    for i in range(4):
      nx = cx + dx[i]
      ny = cy + dy[i]
      if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny] and matrix[nx][ny] != '#':
        visited[nx][ny] = True 
        queue.append((nx, ny, steps + 1))
sx = sy = gx = gy = -1
for i in range(n):
  for j in range(m):
    if matrix[i][j] == 'S':
      sx, sy = i, j 
    elif matrix[i][j] == 'G':
      gx, gy = i, j
bfs(sx, sy)