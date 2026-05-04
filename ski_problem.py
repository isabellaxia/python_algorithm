'''
Problem: Ski (Problem ID: 9562)

Given an R x C grid representing a ski area where each cell holds a height
value. Find the longest possible downhill ski path.

Movement rules:
  - Can move left, right, up, or down (NO diagonals)
  - Can only move to a neighbor whose height is STRICTLY LOWER than current
  - Start at the highest point, end at the lowest point
  - Any cell can be a starting point

Goal: Find the LENGTH of the longest strictly decreasing path in the grid.

Input:
  - Line 1: two integers R and C (1 <= R, C <= 100)
  - Next R lines: C space-separated integers representing heights
    (positive integers, all less than 100)

Output:
  - A single integer: the length of the longest downhill path

Example:
  Input:          Output:
  5 5               25
  1  2  3  4  5
  16 17 18 19  6
  15 24 25 20  7
  14 23 22 21  8
  13 12 11 10  9

  (Path: 25-24-23-22-21-20-19-18-17-16-15-14-13-12-11-10-9-8-7-6-5-4-3-2-1)

Constraints:
  - 1 <= R, C <= 100
  - Heights are positive integers less than 100

Approach: DFS with memoization (top-down DP) where dp[i][j] = length of
          longest path starting at cell (i, j), recursing into all valid
          (strictly lower) neighbors.
'''

r, c = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(r)]
length = 0
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
start_x = 0
start_y = 0
all_lengths = []
def dfs(x, y):
  global length
  length += 1
  all_lengths.append(length)
  for i in range(4):
    nx = x + dx[i]
    ny = y + dy[i]
    if 0 <= nx < r and 0 <= ny < c and matrix[x][y] > matrix [nx][ny]:
        dfs(nx, ny)
  length -= 1
for start_x in range(r):
  for start_y in range(c):
    length = 0
    dfs(start_x, start_y)
print(max(all_lengths))