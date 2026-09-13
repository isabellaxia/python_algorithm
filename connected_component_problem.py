"""
Problem: 13. Connected Component [Problem ID: 1056]

Description:
Given an undirected graph with n nodes and m edges, count the total number 
of connected components in the graph.

Input:
- First line: Two positive integers 'n' (number of nodes) and 'm' (number of edges).
- Next 'm' lines: Each line contains a pair of integers representing an edge 
  between two nodes.

Output:
- A single integer representing the total number of connected components.

Constraints:
- 1 <= n, m <= 10000
"""

from collections import deque 
n, m = map(int, input().split())
matrix = [[] for _ in range(n + 1)]
for _ in range(m):
  u, v = map(int, input().split())
  matrix[u].append(v)
  matrix[v].append(u)
visited = [False] * (n + 1)
def bfs(start):
  queue = deque([start])
  visited[start] = True 
  while queue:
    current = queue.popleft()
    for neighbor in matrix[current]:
      if not visited[neighbor]:
        visited[neighbor] = True 
        queue.append(neighbor)
count = 0
for i in range(1, n + 1):
  if not visited[i]:
    bfs(i)
    count += 1
print(count)