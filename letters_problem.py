"""
================================================================================
PROBLEM: LETTERS (USACO / POJ 1980 / Backtracking on Grid)
================================================================================
Overview:
  Given an n x m grid filled with uppercase letters ('A' - 'Z'), start at the top-left 
  cell (0, 0). You can move orthogonally (up, down, left, right) to adjacent cells, 
  with the restriction that you CANNOT enter any cell containing a letter you have 
  already visited on your current path. Find the maximum number of distinct letters 
  you can visit.

Key Constraints & Insights:
  - Grid Size: 1 <= n, m <= 20.
  - Alphabet Size: At most 26 uppercase English letters.
  - Path Upper Bound: The max path length can never exceed 26 (the total number of unique letters).
  - Bitmasking: Since there are only 26 letters ('A'-'Z'), tracking visited letters using 
    a 32-bit integer bitmask (e.g., `visited_mask |= (1 << (letter - 'A'))`) allows 
    O(1) checks and operations.
  - Early Exit Pruning: If max path length reaches 26 at any point, we can terminate 
    the search immediately.

Algorithm Strategy:
  1. Parsing Input:
     - Read grid dimensions `n` and `m`.
     - Read `n` lines of uppercase letter strings.
  2. Depth-First Search (DFS) / Backtracking:
     - State tracking: `dfs(row, col, visited_mask, current_count)`.
     - At each cell `(r, c)`:
       - Update global maximum visited letters `max_count = max(max_count, current_count)`.
       - If `max_count == 26`, prune search immediately.
       - Explore 4 orthogonal directions `(nr, nc)`:
         - Check bounds: `0 <= nr < n` and `0 <= nc < m`.
         - Get letter index `char_idx = ord(grid[nr][nc]) - ord('A')`.
         - Check if letter was already visited: `not (visited_mask & (1 << char_idx))`.
         - If valid and unvisited, mark bit and recursively call `dfs(nr, nc, visited_mask | (1 << char_idx), current_count + 1)`.
  3. Output:
     - Print the maximum count obtained.

Complexity:
  - Time:  O(4^26) worst-case upper bound, but heavily pruned in practice due to the 
           26-letter limit and fast bitmask checks.
  - Space: O(26) maximum recursion stack depth.
================================================================================
"""

n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
visited = []
max_letters = 0
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
def dfs(x, y, curr_len):
  global max_letters
  max_letters = max(max_letters, curr_len)
  for i in range(4):
    nx = x + dx[i]
    ny = y + dy[i]
    if 0 <= nx < n and 0 <= ny < m:
      character = matrix[nx][ny]
      if character not in visited:
        visited.append(character)
        dfs(nx, ny, curr_len + 1)
        visited.pop()
visited.append(matrix[0][0])
dfs(0, 0, 1)
print(max_letters)