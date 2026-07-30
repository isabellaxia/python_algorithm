"""
================================================================================
PROBLEM: Minimum number of steps (Maze Shortest Path)
================================================================================
Overview:
  Given an n x m maze grid containing passageways ('*') and walls ('#'), find 
  the minimum number of steps required to travel from a starting position (a, b) 
  to an endpoint (c, d) moving orthogonally (up, down, left, right). 
  If the endpoint is unreachable, output -1.

Key Constraints & Insights:
  - Grid dimensions: 0 < n, m < 50 (Very small grid size).
  - Unweighted Shortest Path: Since every move has a uniform cost of 1 step, 
    Breadth-First Search (BFS) guarantees finding the shortest path first.
  - Coordinate Indexing: Convert 1-based input coordinates (a, b) and (c, d) 
    to 0-based indices for grid traversal.

Algorithm Strategy:
  1. Parse Input:
     - Read grid dimensions `n` and `m`.
     - Read the `n` string lines representing the maze layout.
     - Read start `(a, b)` and end `(c, d)` coordinates (adjust to 0-based indexing).
  2. Edge Case Check:
     - If the start or end position is invalid or marked as a wall ('#'), return -1.
     - If start equals end, the minimum steps required is 0.
  3. Breadth-First Search (BFS):
     - Initialize a queue with `(start_r, start_c, 0)` representing `(row, col, steps)`.
     - Maintain a 2D boolean grid `visited[n][m]` to avoid processing cells multiple times.
     - Pop cells from the queue and explore valid orthogonal neighbors `(nr, nc)`:
       - Valid neighbor conditions:
         1. In bounds: `0 <= nr < n` and `0 <= nc < m`
         2. Unvisited: `visited[nr][nc] == False`
         3. Walkable: `grid[nr][nc] == '*'`
       - If `(nr, nc) == (end_r, end_c)`, return `steps + 1`.
       - Otherwise, mark as visited and push `(nr, nc, steps + 1)` to the queue.
  4. Unreachable Output:
     - If the BFS queue becomes empty without reaching the target, output -1.

Complexity:
  - Time:  O(n * m) — each cell is visited at most once (max 2,500 operations).
  - Space: O(n * m) — for the queue and `visited` matrix.
================================================================================
"""

n, m = map(int, input().split())
matrix = [list(input().strip()) for _ in range(n)]
a, b, c, d = map(int, input().split())
min_dist = [[float('inf')] * m for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
min_length = float('inf')
def dfs(x, y, path_len):
    global min_length
    if path_len >= min_dist[x][y]:
        return
    min_dist[x][y] = path_len
    if x == c - 1 and y == d - 1:
        min_length = min(min_length, path_len)
        return
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] != '#':
            if path_len + 1 < min_length and path_len + 1 < min_dist[nx][ny]:
                dfs(nx, ny, path_len + 1)
dfs(a - 1, b - 1, 0)
if min_length == float('inf'):
    print(-1)
else:
    print(min_length)