"""
Problem: 14. Fast power (recursion) [ID: 7990]

Description:
    Given three integers x, y, and z, calculate the value of 
    x raised to the power of y (x^y) modulo z.

Input:
    Three integers: x, y, and z.

Output:
    An integer representing the result of (x^y) % z.

Example:
    Input: 2 4 7
    Output: 2 
    (Explanation: 2^4 = 16; 16 % 7 = 2)

Constraints:
    - 0 <= x, y, z <= 10^9 + 7
    - z > 0
    - x + y > 0
    - Time Limit: 200ms
    - Memory Limit: 32000kB
"""

x, y, z = map(int, input().split())
def power(x, y, z):
  if y == 0:
    return 1 % z
  mid = power(x, y//2, z)
  result = (mid * mid) % z
  if y % 2 != 0:
    result = (result * x) % z
  return result
print(power(x, y, z))