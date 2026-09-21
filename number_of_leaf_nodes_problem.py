"""
Problem: 10. The number of leaf nodes [Problem ID: 9524][cite: 11]

Description:
Given a tree with N nodes numbered from 1 to N, rooted at node 1, find the total 
number of leaf nodes and list their node IDs in ascending order[cite: 11].

Input:
- First line: An integer N representing the number of nodes[cite: 11].
- Next N lines: An N x N adjacency matrix of 0s and 1s, where a 1 at row i and 
  column j indicates an edge between node i and node j[cite: 11].

Output:
- First line: An integer representing the total count of leaf vertices[cite: 11].
- Second line: A space-separated list of IDs of each leaf vertex in ascending order[cite: 11].
"""

n = int(input())
tree = [list(map(int, input().strip())) for _ in range(n)]
leaves = []
def dfs(node, parent):
  has_children = False 
  for next in range(n):
    if tree[node][next] == 1 and next != parent:
      has_children = True 
      dfs(next, node)
  if not has_children:
    if n == 1 or node != 0:
      leaves.append(node + 1)
dfs(0, -1)
leaves.sort()
print(len(leaves))
print(*leaves)