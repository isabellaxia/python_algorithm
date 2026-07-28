"""
================================================================================
PROBLEM: Permutation
================================================================================
Overview:
  Given an integer n (1 <= n <= 9), generate and print all permutations of the 
  numbers from 1 to n in ascending (lexicographical) order.

Key Requirements:
  - Recursive Backtracking: Output permutations using recursion.
  - Lexicographical Ordering: Iterate choices from 1 to n in increasing order to 
    guarantee natural lexicographical output.
  - Formatting: Print each permutation on a new line, typically space-separated.

Algorithm Strategy:
  1. Backtracking / DFS:
     - Maintain an array/list of current path numbers and a `used` boolean array 
       (or bitmask) to track numbers already placed in the current path.
  2. Recursive Step:
     - Loop through numbers `i` from 1 to `n`:
       - If `i` is not yet used, mark it as used, append `i` to the current path, 
         and recurse to the next depth.
       - Backtrack by unmarking `i` and removing it from the path.
  3. Base Case:
     - When the current path length reaches `n`, print the permutation and return.

Constraints:
  - 1 <= n <= 9
  - Max permutations: 9! = 362,880 (Runs in well under 100ms).

Complexity:
  - Time:  O(n * n!) — Generates n! permutations, each taking O(n) time to print.
  - Space: O(n) — Call stack depth and path storage are bounded by n.
================================================================================
"""

n = int(input())
perms = [0] * n
visited = [False] * (n + 1)
output = []
def dfs(n, count):
  if n == count:
    output.append(' '.join(map(str, perms)))
    return
  for i in range(1, n + 1):
    if visited[i] == False:
      perms[count] = i 
      visited[i] = True
      dfs(n, count + 1)
      visited[i] = False
dfs(n, 0)
print('\n'.join(output))