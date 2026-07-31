"""
================================================================================
PROBLEM: C - Cow Tipping
================================================================================
Description:
  Farmer John's N^2 cows (1 <= N <= 10) are arranged in an N x N square grid. 
  Some cows are tipped over (1) and others are on their feet (0).

  Farmer John has a machine, the Cow-Untipperator 3000, that can toggle the state 
  of all cows in any "upper-left rectangle" (subgrid starting at (1,1) up to 
  some cell (r, c)).

  Farmer John wants to find the MINIMUM number of machine applications required 
  to restore all cows to their upright state (all 0s).

INPUT FORMAT (file cowtip.in):
  - The first line contains the integer N.
  - The next N lines each contain a binary string of N characters representing 
    the state of each cow (0 = upright, 1 = tipped over).

OUTPUT FORMAT (file cowtip.out):
  - Print the minimum number of times Farmer John needs to apply the machine.

Example Input:
  3
  001
  111
  111

Example Output:
  2

Explanation:
  - Applying the machine to the 3x3 rectangle toggles all cells:
    001    110
    111 -> 000
    111    000
  - Next, applying the machine to the 1x2 rectangle (upper row, first two columns) 
    toggles those two 1s back to 0s, resulting in all 0s. Total operations = 2.

Strategy / Greedy Approach:
  - Process cells from the bottom-right corner (N-1, N-1) back to top-left (0, 0).
  - The state of cell (i, j) can ONLY be changed by an upper-left flip covering 
    (r, c) where r >= i and c >= j.
  - If we scan rows from bottom-to-top and columns from right-to-left, when we 
    reach cell (i, j), no future operation on cells (i', j') with i' < i or j' < j 
    will ever affect cell (i, j) again!
  - Thus, if cell (i, j) is currently '1', we MUST perform a toggle operation on 
    the upper-left rectangle extending to (i, j).

Problem credits: Nathan Pinsker
================================================================================
"""

import sys
sys.stdin = open('cowtip.in', 'r')
sys.stdout = open('cowtip.out', 'w')
def solve():
    n = int(input())
    grid = [list(map(int, input().strip())) for _ in range(n)]
    ans = 0
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if grid[i][j] == 1:
                ans += 1
                for x in range(i + 1):
                    for y in range(j + 1):
                        grid[x][y] = 1 - grid[x][y] 
    print(ans)
solve()