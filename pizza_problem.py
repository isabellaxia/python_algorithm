"""
Problem: 9657. Pizza

Summary:
    Determine the maximum number of pieces a pizza can be divided into using 
    exactly 'N' straight cuts. Each visitor must receive at least one piece.

Rules:
    1. You are allowed to make exactly N straight cuts across the pizza.
    2. To maximize the number of pieces, each new cut should intersect all 
       previous cuts at unique points (no three lines should meet at one point).

Mathematical Pattern:
    The sequence follows the formula for the maximum number of regions created 
    by n lines in a plane: 
    f(n) = (n^2 + n + 2) / 2

Input:
    N (int): An integer representing the number of cuts (1 <= N <= 100).

Output:
    (int): The maximum number of pizza pieces possible.

Example Walkthrough:
    - 1 cut:  2 pieces
    - 2 cuts: 4 pieces
    - 3 cuts: 7 pieces (Sample Input)
    - 4 cuts: 11 pieces

Technical Constraints:
    - Time Limit: 1s
    - Memory Limit: 512M
"""

n = int(input())
def pizza(n):
  if n == 1:
    return n + 1
  else:
    return pizza(n - 1) + n
print(pizza(n))