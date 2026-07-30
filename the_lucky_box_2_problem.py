"""
================================================================================
PROBLEM: The Lucky Box 2 (Permutations without replacement)
================================================================================
Overview:
  An opaque box contains 9 balls numbered 1 to 9. Draw a ball `n` times WITHOUT 
  replacement. Output all possible sequences of results in lexicographical order 
  from small to large, space-separated on each line.

Key Requirements:
  - Partial Permutations (P(9, n)): Since balls are NOT put back into the box, 
    each number from 1 to 9 can be drawn at most once per sequence.
  - Lexicographical Order: Exploring numbers in increasing order (1 to 9) at 
    each depth ensures output is naturally sorted.
  - Output Format: Print each sequence space-separated, one sequence per line.

Algorithm Strategy:
  1. Recursive Backtracking / DFS:
     - Maintain a `used` boolean array/bitmask of size 10 to keep track of drawn balls.
     - Maintain a `path` list storing the current sequence of numbers.
  2. Recursive Step:
     - At depth `d` from 0 to `n - 1`:
       - Loop `num` from 1 to 9.
       - If `num` is not used:
         - Mark `used[num] = True` and append `num` to `path`.
         - Recurse to depth `d + 1`.
         - Backtrack: unmark `used[num] = False` and pop `num`.
  3. Base Case:
     - When `len(path) == n`, print the elements in `path` separated by spaces.

Constraints:
  - 1 <= n <= 5
  - Max total sequences: P(9, 5) = 9! / 4! = 15,120 permutations.

Complexity:
  - Time:  O(n * P(9, n)) — at most 15,120 output lines, generated in under 50ms.
  - Space: O(n) — depth of recursion stack and storage for current path (up to 5).
================================================================================
"""

n = int(input())
path = []
is_drawn = [False] * 10
def dfs():
  if len(path) == n:
    print(*path)
    return
  for ball in range(1, 10):
    if is_drawn[ball] == False:
      is_drawn[ball] = True 
      path.append(ball)
      dfs()
      path.pop()
      is_drawn[ball] = False 
dfs()