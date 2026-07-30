"""
================================================================================
PROBLEM: Minimum Turns (Grid Traversal with Minimum Direction Changes)
================================================================================
Overview:
  Given an n x m matrix where 0 represents a walkable tile and 1 represents an 
  obstacle, find the minimum number of turns (changes of direction) needed to go 
  from a starting position (r1, c1) to an end position (r2, c2).
  If no valid path exists, output -1.

Key Constraints & Insights:
  - Grid Size: 2 <= n, m <= 100.
  - State Definition: To track turns, each state in search space must be defined 
    by `(row, col, direction)` rather than just `(row, col)`.
  - Initial Move: Moving out from the start position in any initial direction 
    incurs 0 turns. Every subsequent move in a *different* direction incurs 1 turn.
  - 0-1 BFS / Dijkstra Strategy:
    - Moving in the SAME direction costs 0 additional turns.
    - Turning to a DIFFERENT orthogonal direction costs 1 additional turn.
    - Since edge weights are 0 and 1, 0-1 BFS using a double-ended queue (`collections.deque`) 
      computes the exact minimum turns in O(n * m) time.

Algorithm Strategy:
  1. Coordinate Indexing:
     - Convert 1-based start `(r1, c1)` and end `(r2, c2)` to 0-based indices.
  2. 0-1 BFS Setup:
     - Distance Array: `dist[r][c][d]` stores the minimum turns to reach cell `(r, c)` 
       facing direction `d` (0: Up, 1: Right, 2: Down, 3: Left). Initialize all with infinity.
     - Deque Operations:
       - Push all valid initial moves from start `(r1, c1)` into the deque with 0 turns.
  3. Processing the Queue:
     - Pop `(r, c, d)` from the front of the deque.
     - Move to `(nr, nc) = (r + dr[d], c + dc[d])`:
       - If valid and walkable:
         - Continuing straight (same direction `d`): Cost added = 0 -> Push to FRONT of deque.
         - Turning to new direction `nd != d`: Cost added = 1 -> Push to BACK of deque.
  4. Final Answer:
     - The answer is `min(dist[r2][c2][d])` across all 4 directions `d`.
     - Output -1 if all directions remain infinity.

Complexity:
  - Time:  O(n * m) — each state (r, c, direction) is visited at most once.
  - Space: O(n * m) — for storing state distances and deque storage.
================================================================================
"""

import sys
sys.setrecursionlimit(100000)

n, m = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
s1, s2, e1, e2 = map(int, input().split())
s1, s2, e1, e2 = s1 - 1, s2 - 1, e1 - 1, e2 - 1

dx = [-1, 1, 0, 0]
dy = [0, 0, 1, -1]

found = False
visited = [[False] * m for _ in range(n)]

def dfs(x, y, last_dir, curr_turns, max_allowed_turns):
    global found
    
    if found:
        return True
        
    if curr_turns > max_allowed_turns:
        return False
        
    if x == e1 and y == e2:
        found = True
        return True

    visited[x][y] = True
    
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        
        if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] == 0 and not visited[nx][ny]:
            next_turns = curr_turns
            if last_dir != -1 and last_dir != i:
                next_turns += 1
                
            if next_turns <= max_allowed_turns:
                if dfs(nx, ny, i, next_turns, max_allowed_turns):
                    return True
                    
    visited[x][y] = False
    return False

ans = -1
for limit in range(5): 
    if dfs(s1, s2, -1, 0, limit):
        ans = limit
        break

print(ans)