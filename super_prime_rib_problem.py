"""
================================================================================
PROBLEM: Superprime Rib (USACO Superprime Rib)
================================================================================
Overview:
  A "special prime number" (or right-truncatable prime) of length N is an N-digit 
  number such that every prefix of the number is also a prime. 
  For example, for 7331: 7, 73, 733, and 7331 are all prime numbers.
  Given N (1 <= N <= 8), generate and print all special prime numbers of length N 
  in ascending order, one per line.

Key Constraints & Insights:
  - N is very small: 1 <= N <= 8.
  - The first digit must be a 1-digit prime: {2, 3, 5, 7}.
  - Subsequent digits must be odd numbers: {1, 3, 7, 9} (since ending in 0, 2, 4, 5, 6, 8 
    would make the prefix non-prime for lengths >= 2).
  - Search Space: Because the right-truncatable condition is extremely restrictive, 
    there are only 16 special prime numbers of length 8! 
    A simple DFS / Backtracking tree prunes almost all paths instantly.

Algorithm Strategy:
  1. Primality Testing:
     - Trial division up to sqrt(x) checks if `x` is prime in O(sqrt(x)) time.
  2. Backtracking / DFS:
     - Base Case:
       - If current length == N, print the number.
     - Recursive Step:
       - If length == 0, try initial digits in `[2, 3, 5, 7]`.
       - If length > 0, append next digit from `[1, 3, 7, 9]`.
       - If `num * 10 + digit` is prime, recurse to length + 1.

Complexity:
  - Time:  O(1) in practice due to tiny state space (at most a few hundred primality tests).
  - Space: O(N) recursion stack depth.
================================================================================
"""

import math
n = int(input())
first = (2, 3, 5, 7)
other = (1, 3, 7, 9)
def prime_check(num):
  if num < 2:
    return False
  for i in range(2, int(math.isqrt(num)) + 1):
    if num % i == 0:
      return False
  return True
def dfs(sum, k):
  if not prime_check(sum):
    return
  if k == n:
    print(sum)
    return
  for i in range(0, 4):
    dfs(sum * 10 + other[i], k + 1)
for num in first:
  dfs(num, 1)