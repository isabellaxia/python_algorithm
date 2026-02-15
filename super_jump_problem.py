"""
Problem: 6016. Super Jump

Summary:
    Find the number of ways to climb a staircase with 'n' steps using 
    standard steps and a "super jump" ability.

Movement Rules:
    - You can jump 1, 2, or exactly 10 steps at a time.

Input:
    An integer n (1 <= n <= 20).

Output:
    The total number of ways to climb the staircase.

Example (n=4):
    Output: 5 (Ways: 1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2).
"""

n = int(input())
def jump(n):
  if n == 0:
    return 1
  elif n < 0:
      return 0
  else:
    return jump(n-1) + jump(n-2) + jump(n-10)
print(jump(n))