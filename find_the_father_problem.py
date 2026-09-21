"""
Problem: 11. Find the father [Problem ID: 9500][cite: 12]

Description:
Given a tree with 'n' vertices rooted at vertex 1, determine the parent (father) 
of each non-root vertex[cite: 12].

Input:
- Line 1: An integer 'n', representing the total number of vertices in the tree[cite: 12].
- Next n-1 lines: Each line contains two integers 'x' and 'y', representing an undirected 
  edge between vertices x and y[cite: 12].

Output:
- Output n-1 lines[cite: 12].
- The i-th line contains an integer representing the parent (father) of vertex (i + 1)[cite: 12].

Constraints:
- 1 <= n <= 100000[cite: 12]
"""

from collections import deque 
n = int(input())
adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
  x, y = map(int, input().split())
  adj[x].append(y)
  adj[y].append(x)
parent = [0] * (n + 1)
def bfs():
  queue = deque([1])
  visited = [False] * (n + 1) 
  while queue:
    node = queue.popleft()
    for neighbor in adj[node]:
      if not visited[neighbor]:
        parent[neighbor] = node 
        visited[neighbor] = True 
        queue.append(neighbor)
bfs()
for v in range(2, n + 1):
  print(parent[v])