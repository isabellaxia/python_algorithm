"""
Problem: 3. Calculate f_n(n) III [ID: 8303]

Description:
    Define a set of functions with two parameters, 'a' and 'b', denoted as f_a(b). 
    In this context, 'a' identifies which function in the hierarchy is being 
    considered, while 'b' is the actual input value.

Mathematical Definitions:
    - Base function: f_1(n) = n^2 + 2
    - Recursive definition: f_n(n) = f_{n-1}(1) + f_{n-1}(2) + ... + f_{n-1}(n)

Task:
    Write a program to find the value of f_n(n) for a given positive integer n.

Input:
    A positive integer n.

Output:
    A positive integer equal to the value of f_n(n).

Constraints:
    - 1 <= n <= 10.
    - Time Limit: 200ms.
    - Memory Limit: 32000kB.

Example:
    Input: 1
    Output: 3
    Explanation: f_1(1) = 1^2 + 2 = 3.
"""

n = int(input())
def function(current, n):
  if current == 1:
    return n ** 2 + 2
  sum = 0
  for i in range(1, n + 1):
    sum += function(current - 1, i)
  return sum
print(function(n, n))