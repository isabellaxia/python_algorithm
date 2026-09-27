"""
Problem: 3. The number of Child nodes of the tree nodes [Problem ID: 9522][cite: 15]

Description:
Given a tree with N nodes numbered from 1 to N, rooted at node 1, calculate the 
number of child nodes for each node in the tree[cite: 15].

Input:
- Line 1: An integer N representing the total number of nodes[cite: 15].
- Next N lines: An N x N adjacency matrix of 0s and 1s, where a 1 at row i and 
  column j indicates an edge between node i and node j[cite: 15].

Output:
- A single line containing N space-separated integers representing the number 
  of direct child nodes for node 1 through node N, respectively[cite: 15].
"""

from collections import deque 
n = int(input())
matrix = [list(map(int, input().strip())) for _ in range(n)]
children_count = [0] * n
visited = [False] * n
def bfs():
  queue = deque([0])
  visited[0] = True 
  while queue:
    node = queue.popleft()
    for neighbor in range(n):
      if matrix[node][neighbor] == 1 and not visited[neighbor]:
        children_count[node] += 1
        visited[neighbor] = True 
        queue.append(neighbor)
bfs()
print(*children_count)
