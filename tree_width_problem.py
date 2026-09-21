"""
Problem: 9. Tree Width [Problem ID: 9521][cite: 10]

Description:
Given a tree with N nodes numbered from 1 to N, rooted at node 1, calculate the width 
of the tree[cite: 10]. The width of a given level is defined as the number of nodes on that 
level, and the width of the entire tree is the maximum width across all levels[cite: 10].

Input:
- Line 1: An integer N representing the number of nodes (1 <= N <= 1000)[cite: 10].
- Next N lines: An N x N adjacency matrix represented by strings of '0' and '1', 
  where '1' at row i, column j indicates an edge between node i and node j[cite: 10].

Output:
- A single integer representing the maximum width of the tree[cite: 10].

Constraints:
- 1 <= N <= 1000[cite: 10]
"""

from collections import deque 
n = int(input())
tree = [list(map(int, input().strip())) for _ in range(n)]
visited = [False] * n 
def bfs():
  queue = deque([0])
  visited[0] = True
  max_width = 0
  while queue:
    current_level_width = len(queue)
    max_width = max(max_width, current_level_width)
    for _ in range(current_level_width):
      node = queue.popleft()
      for next in range(n):
        if tree[node][next] == 1 and visited[next] == False:
          visited[next] = True 
          queue.append(next)
  return max_width
print(bfs())