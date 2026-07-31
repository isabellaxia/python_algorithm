"""
================================================================================
PROBLEM: D - The Great Revegetation
================================================================================
Description:
  Farmer John has N pastures (2 <= N <= 100) and 4 types of grass seeds (labeled 1 to 4).
  He has M cows (1 <= M <= 150). Each cow has two favorite pastures and demands 
  that they be planted with DIFFERENT grass seed types.
  
  Additionally, no pasture is a favorite of more than 3 cows (meaning max degree <= 3).

  We need to assign a seed type (1..4) to each pasture such that all cows' requirements 
  are satisfied. If there are multiple valid assignments, output the one that forms 
  the lexicographically smallest N-digit number.

INPUT FORMAT (file revegetate.in):
  - First line: N and M.
  - Next M lines: pairs of pastures representing the two favorite pastures of each cow.

OUTPUT FORMAT (file revegetate.out):
  - An N-digit string of numbers in range 1..4, where the i-th digit represents the 
    seed type for pasture i.
================================================================================
"""

import sys
sys.stdin = open('revegetate.in', 'r')
sys.stdout = open('revegetate.out', 'w')
n, m = map(int, input().split())
pastures = []
for _ in range(m):
    u, v = map(int, input().split())
    pastures.append((u, v))
grass = [0] * (n + 1)
for i in range(1, n + 1):
    for g in range(1, 5):
        conflict = False
        for u, v in pastures:
            if u == i and grass[v] == g:
                conflict = True
            if v == i and grass[u] == g:
                conflict = True
        if not conflict:
            grass[i] = g
            break
print("".join(str(g) for g in grass[1:]))