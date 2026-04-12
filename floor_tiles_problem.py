"""
Problem: 1. Floor Tiles [ID: 1698]

Description:
    Calculate the number of ways to cover an 'n x 3' grid floor using 
    tiles of size 1x1 and 2x2. The tiles must cover the grid completely 
    without overlapping. Since the resulting number can be very large, 
    the final answer should be output modulo 12345.

Input:
    An integer n representing the length of the 'n x 3' floor (1 <= n <= 1000).

Output:
    An integer representing the total number of unique tiling options, 
    modded by 12345.

Example:
    Input: 2
    Output: 3
    Explanation: For a 2x3 floor, there are 3 distinct ways to arrange 
    the 1x1 and 2x2 tiles.

Technical Constraints:
    - Time Limit: 2000ms
    - Memory Limit: 65536kB
"""

n = int(input())
memo = {1: 1, 2: 3}
def floor(n):
  if n in memo:
      return memo[n]
  memo[n] = floor(n-1) + 2*floor(n-2)
  return memo[n]
print(floor(n) % 12345)