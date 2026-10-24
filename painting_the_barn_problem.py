"""
Problem: 8. Painting the Barn [Problem ID: 15380][cite: 17]

Description:
Farmer John paints N rectangular regions on a 2D x-y plane representing the side of his barn[cite: 17]. 
Each rectangle's sides are parallel to the coordinate axes[cite: 17]. Calculate the total area of 
the barn that ends up covered with exactly K coats of paint after all N rectangles are painted[cite: 17].

Input:
- Line 1: Two integers 'N' (number of rectangles) and 'K' (target number of coats)[cite: 17].
- Next N lines: Four integers x1, y1, x2, y2 describing the lower-left corner (x1, y1) 
  and upper-right corner (x2, y2) of a painted rectangle[cite: 17].

Output:
- A single integer representing the total area covered by exactly K coats of paint[cite: 17].

Constraints:
- 1 <= K <= N <= 10^5[cite: 17]
- 0 <= x, y <= 1000[cite: 17]
- All rectangles have positive area[cite: 17]
"""

n, k = map(int, input().split())
difference = [[0] * (1002) for _ in range(1002)]
for _ in range(n):
  x1, y1, x2, y2 = map(int, input().split())
  difference[x1][y1] += 1
  difference[x1][y2] -= 1
  difference[x2][y1] -= 1
  difference[x2][y2] += 1
answer = 0
coats = [[0] * (1002) for _ in range(1002)]
for i in range(1001):
  for j in range(1001):
    coats[i][j] = difference[i][j] + (coats[i - 1][j] if i > 0 else 0) + (coats[i][j - 1] if j > 0 else 0) - (coats[i - 1][j - 1] if (i > 0 and j > 0) else 0)
    if coats[i][j] == k:
      answer += 1
print(answer)