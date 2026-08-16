"""
Problem: 1. Shortest Path of Pawn (2D Grid BFS)
----------------------------------------------
Goal:
    Find the minimum number of moves for a pawn to travel from start position 
    (x1, y1) to end position (x2, y2) on an n x n chessboard.

Movement Rules:
    - Moves can be in 4 directions: North, South, East, West.
    - Each move can cover either 1 or 2 spaces at a time in a chosen direction:
      (dx, dy) in {(0, 1), (0, 2), (0, -1), (0, -2), 
                   (1, 0), (2, 0), (-1, 0), (-2, 0)}.

Approach:
    1. Perform Breadth-First Search (BFS) starting from (x1, y1) with distance 0.
    2. Maintain a queue storing (x, y, distance) and a 2D visited array to track
       processed coordinates.
    3. From current position (x, y), generate all 8 valid move destinations.
    4. For each destination within bounds [0, n-1] and unvisited, mark as visited 
       and push to the queue with distance + 1.
    5. Return distance as soon as (x2, y2) is reached.

Complexity:
    - Time Complexity: O(n^2) — each cell of the n x n grid is visited at most once.
    - Space Complexity: O(n^2) — for the visited tracking array and BFS queue.
"""

from collections import deque
n = int(input())
startx, starty = map(int, input().split())
endx, endy = map(int, input().split())
dx = [-1, 1, 0, 0, -2, 2, 0, 0]
dy = [0, 0, -1, 1, 0, 0, -2, 2]
def bfs(sx, sy):
  if sx == endx and sy == endy:
    return 0
  queue = deque([(sx, sy, 0)])
  visited = [[False] * n for _ in range(n)]
  visited[sx][sy] = True 
  while queue:
    x, y, steps = queue.popleft()
    for i in range(8):
      nx = x + dx[i]
      ny = y + dy[i]
      if nx == endx and ny == endy:
        return steps + 1
      if 0 <= nx < n and 0 <= ny < n and not visited[nx][ny]:
        visited[nx][ny] = True
        queue.append((nx, ny, steps + 1))
print(bfs(startx, starty))