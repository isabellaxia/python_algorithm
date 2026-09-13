"""
Problem: Sliding Puzzle (Chess 8) [Problem ID: 8122]

Description:
Given a 3x3 chessboard containing 8 numbered pieces (1 to 8) and one empty space (0),
determine the minimum number of moves required to transform an initial board layout into a
fixed target layout. Adjacent pieces can be moved into the empty space.

Target Layout ("123804765"):
1 2 3
8 0 4
7 6 5

Input:
A 9-digit string representing the initial board state.

Output:
A single integer representing the minimum number of moves to reach the target state.
Outputs 0 if the target is unreachable.
"""

from collections import deque
initial = input()
v1 = {initial: 0}
v2 = {'123804765': 0}
def bfs():
  if initial == '123804765':
    return 0
  q1 = deque([(initial)])
  q2 = deque([("123804765")])
  while q1 and q2:
    for _ in range(len(q1)):
      c1 = q1.popleft()
      for neighbor in get_neighbors(c1):
        if neighbor in v2:
          return v1[c1] + 1 + v2[neighbor]
        if neighbor not in v1:
          v1[neighbor] = v1[c1] + 1
          q1.append(neighbor)
    for _ in range(len(q2)):
      c2 = q2.popleft()
      for neighbor in get_neighbors(c2):
        if neighbor in v1:
          return v2[c2] + 1 + v1[neighbor]
        if neighbor not in v2:
          v2[neighbor] = v2[c2] + 1
          q2.append(neighbor)
def get_neighbors(c):
  i = c.index('0')
  neighbors = []
  clist = list(c)
  if i >= 3:
    clist = list(c)
    clist[i], clist[i - 3] = clist[i - 3], clist[i]
    neighbors.append(''.join(clist))
  if i <= 5:
    clist = list(c)
    clist[i], clist[i + 3] = clist[i + 3], clist[i]
    neighbors.append(''.join(clist))
  if i % 3 != 0:
    clist = list(c)
    clist[i], clist[i - 1] = clist[i - 1], clist[i]
    neighbors.append(''.join(clist))
  if i % 3 != 2:
    clist = list(c)
    clist[i], clist[i + 1] = clist[i + 1], clist[i]
    neighbors.append(''.join(clist))
  return neighbors
print(bfs())