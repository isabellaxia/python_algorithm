"""
Problem: 7. Forest Queries [Problem ID: 14107][cite: 16]

Description:
Given an n x n grid representing a forest where each square is either empty ('.') 
or contains a tree ('*'), process q queries[cite: 16]. Each query asks for the total number 
of trees contained within a specified rectangular subgrid defined by its top-left 
and bottom-right corner coordinates[cite: 16].

Input:
- Line 1: Two integers 'n' (grid size) and 'q' (number of queries)[cite: 16].
- Next n lines: Each line has n characters representing the forest layout ('.' for empty, '*' for tree)[cite: 16].
- Next q lines: Four integers y1, x1, y2, x2 representing the top-left (y1, x1) and 
  bottom-right (y2, x2) coordinates of each query rectangle[cite: 16].

Output:
- For each query, print a single integer representing the number of trees in the given rectangle[cite: 16].

Constraints:
- 1 <= n <= 1000[cite: 16]
- 1 <= q <= 2 * 10^5[cite: 16]
- 1 <= y1 <= y2 <= n[cite: 16]
- 1 <= x1 <= x2 <= n[cite: 16]
"""

n, q = map(int, input().split())
forest = [list(map(str, input().strip())) for _ in range(n)]
tree_pref = [[0] * (n + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
  for j in range(1, n + 1):
    value = 1 if forest[i - 1][j - 1] == '*' else 0
    tree_pref[i][j] = value + tree_pref[i - 1][j] + tree_pref[i][j - 1] - tree_pref[i - 1][j - 1]
for a in range(q):
  r1, c1, r2, c2 = map(int, input().split())
  answer = tree_pref[r2][c2] - tree_pref[r1 - 1][c2] - tree_pref[r2][c1 - 1] + tree_pref[r1 - 1][c1 - 1]
  print(answer)
