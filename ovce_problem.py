'''
Problem: Ovce (Problem ID: 13015)

A backyard grid where each cell is one of:
  - '.' empty land
  - '#' fence
  - 'o' sheep (stands on empty land)
  - 'v' wolf (stands on empty land)

Connected empty land cells (horizontal/vertical) form a "sheepfold".
Empty land that can escape the backyard (reach the border without crossing
a fence) does NOT belong to any sheepfold.

Rules per sheepfold:
  - If sheep > wolves: sheep use their horns to kill the wolves
      -> all wolves in that sheepfold die, sheep survive
  - If wolves >= sheep: wolves eat the sheep
      -> all sheep in that sheepfold die, wolves survive

Goal: After all sheepfold battles resolve, output the total number of
      surviving sheep and surviving wolves across the entire grid.

Input:
  - Line 1: two integers R and C (3 <= R, C <= 250)
  - Next R lines: C characters each ('.' , '#', 'o', 'v')

Output:
  - Two integers: total surviving sheep and total surviving wolves

Examples:
  Input 1:  Output 1:    Input 2:  Output 2:
  9 12        3 5          3 5       2 3
  (grid)                  .o#vv
                          .o#v.
                          .v#o.

Constraints:
  - 30% of data: R, C <= 30
  - 100% of data: 3 <= R, C <= 250

Approach: BFS/DFS flood-fill to find enclosed regions (sheepfolds),
          count sheep and wolves per region, apply the battle rule,
          and sum up survivors.
'''

import sys
sys.setrecursionlimit(100000)
input = sys.stdin.readline
r, c = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(r)]
visited = [[False] * c for _ in range(r)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
def dfs(x, y):
  sheep = 0
  wolf = 0
  if matrix[x][y] == 'o':
    sheep += 1
  elif matrix[x][y] == 'v':
    wolf += 1
  visited[x][y] = True
  for i in range(4):
    nx = x + dx[i]
    ny = y + dy[i]
    if 0 <= nx < r and 0 <= ny < c:
      if visited[nx][ny] == False and matrix[nx][ny] != '#':
        s, w = dfs(nx, ny)
        sheep += s
        wolf += w
  return sheep, wolf
totals = 0
totalw = 0
for i in range(0, r):
  for j in range(0, c):
    if visited[i][j] == False and matrix[i][j] != '#':
      s, w = dfs(i, j)
      if s > w:
        totals += s
      else:
        totalw += w
print (totals, totalw)