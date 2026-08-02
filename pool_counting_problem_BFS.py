'''
14. Pool Counting

Description
Farmer John has a rectangular field of land with dimensions N x M. Each cell in the land can either be dry land (represented by '0') or covered in water (represented by '1'). Pools are formed by grouping together any connected cells that are covered by water. Cells are connected if they are adjacent or diagonally connected (all 8 surrounding cells are connected) Farmer John needs your help to determine the number of distinct pools in his land. Given the grid representation of his land, you must output the number of distinct pools.

Input
The input consists of two integers, N and M, on the first line separated by a single space. Following this are N lines, each containing a string of M characters representing the cells of the grid. Each character in the string is either '0' or '1', with no delimiters between characters in each line.

Output
The output should consist of a single integer representing the number of distinct pools in the grid.

Examples
Input 1
5 5
10011
10010
11011
01000
11010

Output 1
3

Constraint
1<=N<=100; 1<=M<=100
'''

from collections import deque
n, m = map(int, input().split())
matrix = [list(map(int, input().strip())) for _ in range(n)]
queue = deque()
dx = [-1, 1, 0, 0, 1, -1, -1, 1]
dy = [0, 0, -1, 1, -1, 1, -1, 1]
def bfs(x, y):
  queue.append((x, y))
  matrix[x][y] = 2
  while queue:
    r, c = queue.popleft()
    for i in range(8):
      nx = r + dx[i]
      ny = c + dy[i]
      if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] == 1:
        matrix[nx][ny] = 2
        queue.append((nx, ny))
count = 0
for i in range(len(matrix)):
  for j in range(len(matrix[0])):
    if matrix[i][j] == 1:
      count += 1
      bfs(i, j)
print(count)