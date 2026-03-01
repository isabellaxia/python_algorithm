"""
Module for calculating the Ackermann function value A(m, n).

Problem Summary:
----------------
Compute the value of the Ackermann function, a classic example of a 
highly recursive function used in theoretical computer science.

Recursive Logic:
----------------
The function value is defined as:
1. If m = 0: Return n + 1.
2. If m > 0 and n = 0: Return A(m - 1, 1).
3. If m > 0 and n > 0: Return A(m - 1, A(m, n - 1)).

Constraints:
------------
- Domain: m <= 3, n <= 10.
- Time Limit: 1000ms; Memory Limit: 524288kB.
- Input: Two non-negative integers m and n.

Example:
--------
Input: 2 3
Output: 9
"""

m, n = map(int, input().split())
def ackmann(m, n):
  if m == 0:
    return n + 1
  elif m > 0 and n == 0:
    return ackmann(m-1, 1)
  elif n > 0:
    return ackmann(m-1, ackmann(m, n-1))
print(ackmann(m, n))