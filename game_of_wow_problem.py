"""
================================================================================
PROBLEM: Game of WOW (World of Warcraft)
================================================================================
Overview:
  Find the minimum number of steps to travel from the Entrance at (0, 0) to the 
  BOSS at (n-1, m-1) in an n x m grid.

Grid Elements:
  - '0': Passable empty space (cost: 1 step).
  - '1': Minion / obstacle (impassable).
  - Uppercase Letters ('A'-'Z'): Teleport portals paired by letter. Entering 
    one portal immediately teleports the player to its matching paired portal 
    (cost: 0 additional steps).

Key Portal Rules:
  1. Instant Teleportation: Stepping onto a portal cell instantly places the 
     player at the target paired portal location.
  2. One-Way Loop Prevention: To reuse a portal, the player must first step 
     off the destination portal to an adjacent cell before re-entering.

Algorithm Strategy:
  1. Portal Pre-computation: Pre-map each portal character to its matching 
     pair coordinates.
  2. Standard BFS: Use Breadth-First Search (BFS) to find the unweighted 
     shortest path from (0, 0) to (n-1, m-1).
  3. Portal Traversal: When moving into a cell containing a portal character:
     - Instantly replace the destination state with the paired portal's location.
     - Enqueue the paired location with the same distance as entering the portal.

Complexity:
  - Time:  O(N * M) — Each grid cell and portal state is visited at most once.
  - Space: O(N * M) — Storage for the visited array and BFS queue.
================================================================================
"""

from collections import deque
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
distance = [[-1] * m for _ in range(n)]
distance[0][0] = 0
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
q = deque([(0, 0)])
teleport = {}
def bfs():
    for a in range(n):
        for b in range(m):
            if 'Z' >= matrix[a][b] >= 'A':
                if matrix[a][b] in teleport:
                    teleport[matrix[a][b]].append((a, b))
                else:
                    teleport[matrix[a][b]] = [(a, b)]
    
    while q:
        a, b = q.popleft()
        if a == n - 1 and b == m - 1:
            return distance[a][b]
        for i in range(4):
            nx, ny = dx[i] + a, dy[i] + b
            if not (0 <= nx < n and 0 <= ny < m):
                continue
            if matrix[nx][ny] == '1':
                continue
            if matrix[nx][ny] in teleport:
                l = teleport[matrix[nx][ny]]
                if (nx, ny) == l[0]:
                    nx, ny = l[1][0], l[1][1]
                else:
                    nx, ny = l[0][0], l[0][1]
            if distance[nx][ny] != -1:
                continue
            distance[nx][ny] = distance[a][b] + 1
            q.append((nx, ny))
bfs()
if distance[n - 1][m - 1] == -1:
    print("No Solution.")
else:
    print(distance[n-1][m - 1])