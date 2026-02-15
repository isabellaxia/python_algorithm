"""
Problem: 15. Pair of Stairs [ID: 6019]

Description:
    A staircase has 'n' steps, where 'n' is always an even number. 
    You can climb this staircase by taking either 2 steps or 4 steps 
    at a time. Calculate the total number of unique ways to 
    reach the top.

Input:
    An even integer n (1 <= n <= 40).

Output:
    The total number of ways to climb the staircase.

Example:
    Input: 10
    Output: 8
    
    Explanation:
    Since you can only move in increments of 2, this is functionally 
    equivalent to a standard Fibonacci-style climbing problem where 
    steps of 2 and 4 are treated as steps of 1 and 2 units.

Technical Constraints:
    - Time Limit: 1s
    - Memory Limit: 64M
"""

n = int(input())
def stairs(n):
  if n == 0:
    return 1
  elif n < 0:
    return 0
  else:
    return stairs(n - 2) + stairs(n - 4)
print(stairs(n))