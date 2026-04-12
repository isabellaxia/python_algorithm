"""
Problem: 10. digit function [ID: 9374]

Description:
    Define a function digit(n, k) that extracts the k-th digit from the 
    right side of a positive integer n. For example, if n is 31859 and 
    k is 3, the function should return the 3rd digit from the right, 
    which is 8.

Input:
    Two positive integers n and k.

Output:
    A single integer representing the k-th digit from the right of n.

Example:
    Input: 31859 3
    Output: 8
    Explanation:
    Digits from the right:
    9 (1st), 5 (2nd), 8 (3rd), 1 (4th), 3 (5th).

Technical Constraints:
    - Time Limit: 1000ms
    - Memory Limit: 524288kB
"""

n, k = map(int, input().split())
def digit(n, k):
  n1 = str(n)
  if len(n1) >= k:
      w = n1[len(n1)-k]
      j = int(w)
      return j
  else:
      return 0
print(digit(n, k))