"""
Problem: Climbing Stairs (9243)

Description:
    Calculate the number of ways to climb a staircase with 'n' steps.
    You can take 1, 2, or 3 steps at a time.

Requirements:
    - Result must be modulo 998244353.
    - Must use iterative or recursive-with-memoization to pass the time limit.

Technical Specs:
    - Input: Integer n (n <= 1000).
    - Example: n=3 results in 4 ways (1+1+1, 1+2, 2+1, 3).
"""

cache = {0: 0, 1: 1, 2: 2, 3: 4}
n = int(input())
def steps(n):
  if n in cache:
    return cache[n]
  cache[n] = steps(n - 1) + steps(n - 2) + steps(n - 3)
  return cache[n]
print(steps(n) % 998244353)