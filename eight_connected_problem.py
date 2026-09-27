"""
Problem: 1. 8-connected [Problem ID: 1227][cite: 13]

Description:
Given an n x m character matrix consisting of '.' and 'W', calculate the total number of 
8-connected zones (connected components of 'W' cells)[cite: 13]. Two 'W' cells belong to the same 
connected zone if one can be reached from the other by moving horizontally, vertically, 
or diagonally across adjacent 'W' cells[cite: 13].

Input:
- First line: Two integers 'n' and 'm' (1 <= n, m <= 100)[cite: 13].
- Next 'n' lines: Each line contains 'm' characters ('.' representing empty/blocked 
  cells and 'W' representing blue tiles)[cite: 13].

Output:
- A single integer representing the total number of 8-connected zones[cite: 13].

Constraints:
- 1 <= n, m <= 100[cite: 13]
"""

from collections import deque 
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
dx = [-1, 1, 0, 0, 1, -1, 1, -1]
dy = [0, 0, -1, 1, 1, 1, -1, -1]
def bfs(x, y):
  queue = deque([(x, y)])
  matrix[x][y] = '2'
  while queue:
    r, c = queue.popleft()
    for i in range(8):
      nx, ny = dx[i] + r, dy[i] + c 
      if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] == 'W':
        matrix[nx][ny] = '2'
        queue.append((nx, ny))
count = 0
for i in range(n):
  for j in range(m):
    if matrix[i][j] == 'W':
      count += 1
      bfs(i, j)
print(count)