"""
Problem: 7. Pioneers (Multi-Source Grid BFS)
--------------------------------------------
Goal:
    Calculate the infection time for each army leader given multiple initial 
    infection sources in an N x M grid. The plague spreads to adjacent cells 
    (Up, Down, Left, Right) every hour.

Approach:
    1. Multi-Source BFS: Push all A infection sources into the BFS queue 
       simultaneously at distance 0.
    2. Maintain an N x M matrix `dist` initialized to -1 (unvisited). 
       Set `dist[x-1][y-1] = 0` for each infection source.
    3. Run BFS to traverse the entire grid. For each cell, explore its 4 orthogonal 
       neighbors. If a neighbor is valid and unvisited (`dist == -1`), set its distance 
       to `dist[curr] + 1` and append it to the queue.
    4. For each of the B leaders, query and output `dist[x-1][y-1]` in the order 
       given in the input.

Complexity:
    - Time Complexity: O(N * M + A + B) — each grid cell is processed at most once during BFS.
    - Space Complexity: O(N * M) — for the distance matrix and BFS queue.
"""

from collections import deque
n, m, a, b = map(int, input().split())
dist = [[-1] * m for _ in range(n)]
queue = deque()
infection = [list(map(int, input().split())) for _ in range(a)]
for x, y in infection:
  dist[x - 1][y - 1] = 0
  queue.append((x - 1, y - 1))
leaders = [list(map(int, input().split())) for _ in range(b)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
def bfs():
  while queue:
    r, c = queue.popleft()
    for i in range(4):
      nx = r + dx[i]
      ny = c + dy[i]
      if 0 <= nx < n and 0 <= ny < m and dist[nx][ny] == -1:
        dist[nx][ny] = dist[r][c] + 1
        queue.append((nx, ny))
bfs()
for x, y in leaders:
  print(dist[x - 1][y - 1])