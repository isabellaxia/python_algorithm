"""
Problem: What's the pattern [ID: 9623]

Description:
    Identify and output the n-th item of the following sequence: 2, 4, 8, 16, ....
    The pattern is an exponential sequence: f(n) = 2^n.

Technical Specs:
    - Input: A positive integer n (1 <= n <= 10000).
    - Output: The n-th item of the sequence, modulo 10^9 + 7.
    - Constraint: Perform the modulo operation at each step to avoid overflow.

Example:
    Input: 2 -> Output: 4.
"""

'''TEMPLATE CODE'''
import sys
sys.setrecursionlimit(10 ** 6)
'''DO NOT REMOVE THE CODE ABOVE'''
n = int(input())
def pattern(n):
  if n == 0:
    return 0
  elif n == 1:
    return 2
  else:
    return pattern(n - 1) * 2
print(pattern(n) % 1000000007)