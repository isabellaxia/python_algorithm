"""
Problem: 13. Red and black [ID: 8120]

Description:
    A man stands in a rectangular room covered with square tiles that are 
    either red or black. He can only move to adjacent tiles (up, down, left, 
    or right) if the destination tile is black. He cannot step onto red tiles. 
    The goal is to calculate the total number of black tiles he can reach, 
    starting from his initial position.

Input:
    - Multiple data sets.
    - Each set starts with two positive integers, W and H (horizontal and 
      vertical directions).
    - H lines follow, each with W characters:
        '.' represents a black tile.
        '#' represents a red tile.
        '@' represents the man's starting position (on a black tile).
    - Input ends with "0 0", which should not be processed.

Output:
    For each data set, output a single integer representing the number of 
    reachable black tiles (including the starting tile).

Example:
    Input:
    4 2
    @###
    ...#
    0 0
    Output: 4
    Explanation: The man can reach his starting tile plus the three 
    black tiles in the second row.

Technical Constraints:
    - W + H <= 20.
    - Time Limit: 1000ms.
    - Memory Limit: 524288kB.
"""

while True:
  w, h = map(int, input().split())
  if w == 0 and h == 0:
    break
  matrix = []
  startx, starty = 0, 0
  for i in range(h):
    row = list(input())
    matrix.append(row)
    for j in range(w):
      if row[j] == '@':
        startx, starty = i, j
  visited = [[False] * w for _ in range(h)]
  dx = [-1, 1, 0, 0]
  dy = [0, 0, -1, 1]
  count = 0
  def search(x, y):
    global count
    visited[x][y] = True
    count += 1
    for i in range(4):
      newx, newy = x + dx[i], y + dy[i]
      if newx >= 0 and newy >= 0 and newx < h and newy < w and visited[newx][newy] == False:
        if matrix[newx][newy] == '.' or matrix[newx][newy] == '@':
          search(newx, newy)
  search(startx, starty)
  print(count)