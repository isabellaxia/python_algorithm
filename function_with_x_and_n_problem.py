"""
Problem: 9372. Let's Find f(x, n)

Summary:
    Solve for the value of a nested recursive fraction function f(x, n).

Mathematical Structure:
    The function is a continued fraction where:
    f(x, n) = x / (n + x / ((n-1) + x / ((n-2) + ... + x / (1 + x))))

Input:
    A decimal 'x' and an integer 'n'.

Output:
    The value of the function rounded to two decimal places.

Example:
    Input: 1 2 -> Output: 0.40.
"""

x, n = map(float, input().split())
def function(x, n):
  if n == 0:
    return x
  elif n == 1:
    return x/(n + x)
  else:
    return x/(n + function(x, n - 1))
w = function(x, n)
print(f"{w:.2f}")