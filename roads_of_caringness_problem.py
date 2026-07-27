"""
================================================================================
PROBLEM: Roads of Caringness
================================================================================
Overview:
  John the Farmer starts at (0, 0) and must visit all n cows (where 1 <= n <= 12) 
  and return to (0, 0). Movement is strictly axis-aligned (North, South, East, 
  West).

Movement Rules & Path Constraints:
  1. Direction Changes: John can ONLY change directions when he reaches a cow's 
     exact location.
  2. Direct Line of Sight required: To move between two points (from point A to 
     point B), they must share either the same x-coordinate or the same 
     y-coordinate.
  3. Intermediate Cows: When moving directly from point A to point B along a 
     line segment, there CANNOT be any other unvisited/visited cow strictly 
     between A and B (John would hit that cow first and be forced to decide 
     whether to change direction).
  4. Visiting All Cows: Every cow must be visited exactly once before returning 
     to (0, 0).

Algorithm Strategy:
  1. Graph / Adjacency Pre-computation:
     - Treat (0, 0) as node 0 and cows as nodes 1..n.
     - Two nodes i and j have a direct valid path if:
       a. They share the same x or y coordinate (aligned vertically/horizontally).
       b. No other cow lies strictly between them on that line segment.
  2. Backtracking / State-Compression DP (TSP-like traversal):
     - Use DFS/Backtracking or Bitmask Dynamic Programming to explore all valid 
       permutations of visiting all n cows.
     - State tracking: `(current_node, visited_bitmask)`.
     - Base Case: When all n cows are visited (`visited_bitmask == (1 << n) - 1`), 
       check if `current_node` has a valid, unobstructed straight-line path back 
       to (0, 0). If valid, add 1 to the valid path count.

Constraints:
  - 1 <= n <= 12
  - -1000 <= x, y <= 1000

Complexity:
  - Time:  O(n^2 * 2^n) via Bitmask DP, or O(n!) worst-case backtracking with 
           heavy geometric pruning. Well within the 1000ms limit for n <= 12.
  - Space: O(n * 2^n) — Memory for state-compression table or recursion depth.
================================================================================
"""

n = int(input())
coordinates = [list(map(int, input().split())) for _ in range(n)]
cows_met = 0
paths = 0
coordinates.append([0, 0])
visited = [False] * (n + 1)
def check(x1, y1, x2, y2):
  if (x1 == x2 and y1 != y2) or (y1 == y2 and  x1 != x2):
    return True
  else:
    return False 
def dfs(x, y):
  global paths
  global cows_met
  if cows_met == n + 1 and x == 0 and y == 0:
    paths += 1
    return
  for c in range(len(coordinates)):
    if coordinates[c] == [0, 0] and cows_met < n:
        continue
    if check(x, y, coordinates[c][0], coordinates[c][1]) == True and visited[c] == False:
      cows_met += 1
      visited[c] = True
      dfs(coordinates[c][0], coordinates[c][1])
      visited[c] = False
      cows_met -= 1
dfs(0, 0)
print(paths)