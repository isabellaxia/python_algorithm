"""
Problem: 14. Ninja Master (1D Grid Shortest Path / BFS)
------------------------------------------------------
Goal:
    Find the minimum stamina consumed to travel from log 1 to log n using teleportation.
    Output -1 if log n is unreachable.

Transitions:
    From log i with magic value a_i:
    - If a_i > 0: Can teleport forward to any log in [i + 1, i + a_i] (bounded by n).
    - If a_i <= 0: Can teleport backward to any log in [1, i + a_i] (note: a_i is non-positive,
                   so i + a_i <= i).

Approach:
    1. Model logs 1 to n as nodes in a graph with unweighted directed edges.
    2. Perform Breadth-First Search (BFS) starting at log 1 with 0 stamina:
       - Maintain a queue storing (current_log, stamina_cost).
       - Maintain a visited array to avoid reprocessing logs.
    3. For the current log i:
       - If a_i > 0, explore reachable forward logs: j in [i + 1, min(n, i + a_i)].
       - If a_i <= 0, explore reachable backward logs: j in [max(1, i + a_i), i - 1].
    4. Return the stamina cost as soon as log n is reached. If the queue empties first, return -1.

Complexity:
    - Time Complexity: O(n) or O(n^2) worst-case using standard BFS (given n <= 2000, 
      O(n^2) easily runs within the 1000ms time limit).
    - Space Complexity: O(n) for queue and visited array.
"""

from collections import deque
n = int(input())
values = [0] + list(map(int, input().split()))
def bfs():
  queue = deque([(1, 0)])
  visited = [False] * (n + 1)
  visited[1]  = True
  while queue:
    curr, cost = queue.popleft()
    if curr == n:
      return cost 
    val = values[curr]
    if val > 0:
      startlog = curr + 1
      endlog = min(n, curr + val)
    else:
      startlog = 1
      endlog = min(n, curr + val)
    for nextlog in range(startlog, endlog + 1):
      if not visited[nextlog]:
        visited[nextlog] = True 
        queue.append((nextlog, cost + 1))
  return -1
print(bfs())