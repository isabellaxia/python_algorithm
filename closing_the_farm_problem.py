"""
Problem: 16. Closing the Farm [Problem ID: 15261]

Description:
Farmer John has N barns connected by M bidirectional paths. Barns are closed one 
by one according to a given permutation. When a barn closes, all paths connected to 
it are removed. Determine whether the network of currently open barns is fully connected 
initially and after each barn closing step.

Input:
- First line: Two integers 'N' and 'M' (1 <= N, M <= 3000).
- Next M lines: Pairs of integers describing bidirectional paths between barns.
- Final N lines: A permutation of numbers 1...N representing the order in which barns 
  are closed.

Output:
- Output N lines, each containing either "YES" or "NO".
  - Line 1: Whether the farm is fully connected initially.
  - Line (i + 1): Whether the remaining open barns are fully connected after the i-th closing.
"""

from collections import deque 
n, m = map(int, input().split())
matrix = [[] for _ in range(n + 1)]
for _ in range(m):
  u, v = map(int, input().split())
  matrix[u].append(v)
  matrix[v].append(u)
order = [int(input()) for _ in range(n)]
closed = [False] * (n + 1)
visited = [False] * (n + 1)
def bfs(start):
  queue = deque([(start)])
  visited[start] = True 
  while queue:
    current = queue.popleft()
    for neighbor in matrix[current]:
      if not visited[neighbor] and not closed[neighbor]:
        visited[neighbor] = True 
        queue.append(neighbor)
for i in range(n):
    visited = [False] * (n + 1)
    bfs(order[-1])
    if visited.count(True) == n - i:
        print("YES")
    else:
        print("NO")
    closed[order[i]] = True 