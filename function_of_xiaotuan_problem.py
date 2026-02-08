"""
Problem: 7075. The Function of Xiao Tuan

Summary:
    Implement a program to compute the value of a recursive 
    mathematical function G(x, y).

Function Definition:
    G(x, y) = 1, if x <= 0 or y <= 0
    G(x, y) = G(x-1, y) + 2*G(x-1, y-1) + 3*G(x, y-1), otherwise

Input:
    One line containing two positive integers x and y.

Output:
    The resulting value of G(x, y).

Constraints:
    - 1 <= x, y <= 10
    - Time Limit: 1000ms
    - Memory Limit: 128000kB

Example:
    Input: 1 1
    Output: 6
    (Calculation: G(1,1) = G(0,1) + 2*G(0,0) + 3*G(1,0) = 1 + 2(1) + 3(1) = 6)
"""

x, y = map(int, input().split())
def xiaotuan(x, y):
  if x <= 0 or y <= 0:
    return 1
  else:
    return xiaotuan(x-1, y) + 2 * xiaotuan(x - 1, y - 1) + 3 * xiaotuan(x, y - 1)
print(xiaotuan(x, y))