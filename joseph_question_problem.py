"""
================================================================================
PROBLEM: 14. Joseph question
================================================================================
Description:
  There are n people sitting in a circle, numbered 1 to n clockwise. One by one, 
  the people are counted all the way up to some number m. When the mth person is 
  reached, this person leaves the circle and the counting starts back again 
  from 1. Your task is to list the people in the order they leave the circle.

Input:
  - One line containing two integers n, m.

Output:
  - A row of n numbers, indicating the order in which the people left.

Examples:
  Input 1:
    3 2

  Output 1:
    2 1 3

Constraint:
  - 1 <= n, m <= 20
================================================================================
"""

from collections import deque
n, m = map(int, input().split())
q = deque(range(1, n + 1))
result = []
while q:
  q.rotate(-(m - 1))
  result.append(q.popleft())
print(*result)