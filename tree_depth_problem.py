"""
Problem: 8. Tree Depth [Problem ID: 9520]

Description:
Given a tree with N nodes numbered from 1 to N rooted at node 1, calculate the depth 
of the tree, defined as the distance from the root to the furthest leaf node.

Input:
- Line 1: An integer N representing the number of nodes (1 <= N <= 1000)[cite: 9].
- Next N lines: An N x N adjacency matrix represented by strings of '0' and '1', 
  where '1' at row i, column j denotes an edge between node i and node j[cite: 9].

Output:
- An integer representing the maximum depth of the tree from the root node 1[cite: 9].

Constraints:
- 1 <= N <= 1000[cite: 9]
"""

n = int(input())
tree = [list(map(int, input().strip())) for _ in range(n)]
visited = [False] * n
def dfs(node, depth):
    visited[node] = True
    max_depth = depth
    for next in range(n):
        if tree[node][next] == 1 and not visited[next]:
            max_depth = max(max_depth, dfs(next, depth + 1))
    return max_depth
print(dfs(0, 0))