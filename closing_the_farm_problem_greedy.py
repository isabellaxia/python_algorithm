"""
Problem: 10. Closing the Farm [Problem ID: 15261]

Description:
Given a farm with N barns and M bidirectional paths, barns are closed one by one in a 
given order, removing all paths adjacent to each closed barn. Determine initially and 
after each barn closing whether all remaining open barns form a single connected component 
("fully connected").

Input:
- Line 1: Two integers 'N' (number of barns) and 'M' (number of paths).
- Next M lines: Each contains two integers representing a bidirectional path between two barns (1..N).
- Next N lines: Each contains a single integer giving a permutation of 1..N specifying the order in which barns are closed.

Output:
- N lines, each containing "YES" or "NO": line 1 indicates whether the farm is initially 
  fully connected, and line i + 1 indicates whether the farm is fully connected after the i-th closing.

Constraints:
- 1 <= N, M <= 3000
"""

n, m = map(int, input().split())
adj = [[] for _ in range(n + 1)]
for _ in range(m):
  a, b = map(int, input().split())
  adj[a].append(b)
  adj[b].append(a)
order = [0]
for _ in range(n):
  order.append(int(input()))
parent = list(range(n + 1))
size = [1] * (n + 1)
def find(x):
  while parent[x] != x:
    parent[x] = parent[parent[x]]
    x = parent[x]
  return x
def union(a, b):
  ra, rb = find(a), find(b)
  if ra == rb:
    return False
  if size[ra] < size[rb]:
    ra, rb = rb, ra
  parent[rb] = ra
  size[ra] += size[rb]
  return True
open_barn = [False] * (n + 1)
comps = 0
ans = []
for i in range(n, 0, -1):
  x = order[i]
  open_barn[x] = True
  comps += 1
  for y in adj[x]:
    if open_barn[y]:
      if union(x, y):
        comps -= 1
  ans.append("YES" if comps == 1 else "NO")
ans.reverse()
for line in ans:
  print(line)