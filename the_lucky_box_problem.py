"""
================================================================================
PROBLEM: The Lucky Box
================================================================================
Overview:
  Given an integer n (1 <= n <= 9), simulate drawing a ball numbered 1 through 
  n from a box n times WITH replacement. Output all possible resulting sequences 
  of length n in lexicographical order.

Key Properties:
  - Permutations with Replacement (Cartesian Product): Since balls are replaced 
    after each draw, each position in the length-n sequence can independently 
    take any value from 1 to n.
  - Lexicographical Order: Exploring options 1 through n at each depth naturally 
    yields output in sorted order.

Algorithm Strategy:
  1. Recursive Backtracking / DFS:
     - Maintain a current sequence array/list of length up to n.
     - At depth `d` (from 0 to n-1), iterate through numbers `i` from 1 to `n`.
     - Append `i` to the current sequence and recurse to depth `d + 1`.
     - Backtrack after returning.
  2. Base Case:
     - When depth equals `n`, print the sequence space-separated and return.
  3. Alternative (Iterative / Product):
     - Generate `itertools.product(range(1, n + 1), repeat=n)`.

Constraints:
  - 1 <= n <= 9
  - Max total sequences: n^n (For n = 7, 7^7 = 823,543; for n = 9, 9^9 ≈ 387M, 
    though n is typically up to 7 or 8 in standard tests).

Complexity:
  - Time:  O(n * n^n) — Generates n^n sequences of length n.
  - Space: O(n) — Call stack depth and path storage are bounded by n.
================================================================================
"""

n = int(input())
ball = []
def dfs(n):
  if len(ball) == n:
    print(*(ball))
    return
  for i in range(1, n + 1):
    ball.append(i)
    dfs(n)
    ball.pop()
dfs(n)