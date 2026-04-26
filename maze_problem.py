'''
Problem 14: Maze (ID: 8015) | 100pts | Bonus Problem
Time Limit: 1000ms | Memory Limit: 32000kB

Description:
    Given an N×M maze with T barriers, find the NUMBER OF WAYS
    to travel from a start cell to a destination cell.
    Each cell can only be visited once per path.
    Movement: up, down, left, right. No barrier at start. 

Input:
    Line 1:     N M T           (rows, cols, number of barriers)
    Line 2:     SX SY FX FY     (start row/col, finish row/col)
    Lines 3+:   BX BY           (barrier coordinates) × T
    Note: coordinates are 1-indexed, subtract 1 for Python

Output:
    Single integer — number of unique paths from start to finish

Constraints:
    1 ≤ N, M ≤ 5

Examples:
    N=2 M=2 T=1 | Start(1,1) End(2,2) | Barrier(1,2)  → 1
    N=5 M=3 T=2 | Start(1,1) End(5,3) | Barriers(2,2)(4,2) → 4
    N=4 M=3 T=1 | Start(1,1) End(4,3) | Barrier(2,2)  → 7

Approach:
    Backtracking DFS — mark cell visited, explore 4 neighbors,
    unmark on the way back. Count each arrival at (FX, FY).
'''

n, m, t = map(int, input().split())
sx, sy, fx, fy = map(int, input().split())
sx -= 1
sy -= 1
fx -= 1
fy -= 1
grid = [[0] * m for _ in range(n)]
for _ in range(t):
    bx, by = map(int, input().split())
    grid[bx-1][by-1] = 1
visited = [[False] * m for _ in range(n)]
def out_of_bounds(x, y):
  return x < 0 or y < 0 or y >= m or x >= n
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
number_of_paths = 0
def dfs(x, y):
  global number_of_paths
  visited[x][y] = True
  if x == fx and y == fy:
    number_of_paths += 1
  else:
    for i in range(4):
      nx = x + dx[i]
      ny = y + dy[i]
      if out_of_bounds(nx, ny) == False and not visited[nx][ny] and grid[nx][ny] != 1:
        dfs(nx, ny)
  visited[x][y] = False
dfs(sx, sy)
print(number_of_paths)