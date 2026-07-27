"""
Problem Summary: "Switching on the Lights"

Grid & Setup:
- An N x N grid of rooms (numbered from (1,1) to (N,N)).
- Room (1,1) starts illuminated; all other rooms start dark.
- Bessie starts in room (1,1).

Movement Rules:
- Bessie can only travel through rooms that are illuminated (lit).
- She can move horizontally or vertically to adjacent rooms:
  (x-1, y), (x+1, y), (x, y-1), or (x, y+1).

Light Switches:
- There are M switches described as (x, y, a, b), meaning a switch in 
  room (x, y) can toggle/turn on the light in room (a, b).
- A room may contain multiple switches, and multiple switches can point 
  to the same room.

Goal:
- Calculate and return the maximum total number of rooms Bessie can illuminate 
  by exploring accessible rooms and flipping available switches.
"""

import sys
sys.setrecursionlimit(20000)

def solve():
    line1 = sys.stdin.readline().split()
    if not line1: return
    n, m = map(int, line1)
    
    switches = {}
    for _ in range(m):
        line = sys.stdin.readline().split()
        if not line: break
        x, y, a, b = map(int, line)
        if (x-1, y-1) not in switches:
            switches[(x-1, y-1)] = []
        switches[(x-1, y-1)].append((a-1, b-1))

    is_lit = [[False] * n for _ in range(n)]
    visited = [[False] * n for _ in range(n)]
    
    is_lit[0][0] = True
    total_lit = 1

    def can_reach(r, c):
        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and visited[nr][nc]:
                return True
        return False

    def dfs(r, c):
        nonlocal total_lit
        if visited[r][c]:
            return
        visited[r][c] = True

        if (r, c) in switches:
            for next_r, next_c in switches[(r, c)]:
                if not is_lit[next_r][next_c]:
                    is_lit[next_r][next_c] = True
                    total_lit += 1
                    if can_reach(next_r, next_c):
                        dfs(next_r, next_c)

        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and is_lit[nr][nc]:
                dfs(nr, nc)

    dfs(0, 0)
    print(total_lit)

solve()