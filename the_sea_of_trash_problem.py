'''
Problem: The Sea of Trash (Problem ID: 8010)

Given an n x m grid where each cell is either:
  - 1 (trash cell)
  - 0 (trash-free cell)

Two cells are connected if they are vertically or horizontally adjacent.
A "trash block" is a connected region of adjacent trash cells (1s).

Goal: Find the number of trash cells in the LARGEST trash block.

Input:
  - Line 1: two integers n and m (1 <= n, m <= 50)
  - Next n lines: m space-separated values (0 or 1)

Output:
  - A single integer: the size of the largest connected trash region

Example:
  Input:       Output:
  5 4            5
  0101
  0111
  1000
  1100
  0101

Approach: BFS or DFS flood-fill to find all connected components of 1s,
          track and return the size of the largest one.
'''

n, m = map(int, input().split())
matrix = [list(map(int, list(input().strip()))) for _ in range(n)]
visited = [[False] * m for _ in range(n)]
all_lengths = []
def out_of_bounds(x, y):
  return x >= n or y >= m or y < 0 or x < 0 or visited[x][y] == 2 or matrix[x][y] == 0
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
startx = 0
starty = 0
length = 0
def dfs(x, y):
  global length
  visited[x][y] = 2
  length += 1
  for i in range(4):
    newx, newy = x + dx[i], y + dy[i]
    if out_of_bounds(newx, newy) == False:
      dfs(newx, newy)
for a in range(n):
  for b in range(m):
    if matrix[a][b] == 1 and visited[a][b] != 2:
        length = 0
        dfs(a, b)
        all_lengths.append(length)
if not all_lengths:
    print(0)
else:
    print(max(all_lengths))