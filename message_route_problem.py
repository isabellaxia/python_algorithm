"""
Problem: 15. Message Route [Problem ID: 14117]

Description:
Given a network of n computers and m connections, determine if computer 1 (Uolevi) 
can send a message to computer n (Maija). If possible, output the minimum number of 
computers on the path along with the sequence of computers forming the route.

Input:
- First line: Two integers 'n' (number of computers) and 'm' (number of connections).
- Next 'm' lines: Two integers 'a' and 'b' representing a connection between computer 'a' 
  and computer 'b'.

Output:
- If a route exists:
  - First line: Integer 'k', the minimum number of computers in the route.
  - Second line: The space-separated list of computer IDs along the valid path from 1 to n.
- If no route exists: Output "IMPOSSIBLE".

Constraints:
- 2 <= n <= 10^5
- 1 <= m <= 2 * 10^5
- 1 <= a, b <= n
"""

from collections import deque 
n, m = map(int, input().split())
matrix = [[] for _ in range(n + 1)]
for _ in range(m):
  u, v = map(int, input().split())
  matrix[u].append(v)
  matrix[v].append(u)
visited = [0] * (n + 1)
def bfs(start):
  queue = deque([(start)])
  visited[start] = start 
  while queue:
    current = queue.popleft()
    for neighbor in matrix[current]:
      if visited[neighbor] == 0:
        visited[neighbor] = current 
        queue.append(neighbor)
bfs(1)
if visited[n] == 0:
  print("IMPOSSIBLE")
else:
  current = n 
  path = []
  while current != 1:
    path.append(current)
    current = visited[current]
  path.append(1)
print(len(path))
print(*path[::-1])