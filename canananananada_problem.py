'''
Canadian Computing Competition: 2026 Stage 1, Junior #4

A snail is crawling across an infinite grid of equally sized squares. It can crawl horizontally (east and west)```python

Canadian Computing Competition: 2026 Stage 1, Junior #4

Problem Summary:
A snail moves across an infinite grid of squares following a sequence of 
cardinal direction movements (N, E, S, W). As it moves, it leaves slime on 
every square it touches.

Key Mechanics:
- The initial starting square becomes slimy.
- Each movement step moves the snail one square at a time for a specified distance.
- Whenever the snail enters a square that is already slimy, it counts as 1 entry.
- A single slimy square can be entered multiple times across the journey.

Task:
Calculate $T$, the total number of times the snail enters a slimy square.

Input Format:
- Line 1: An integer $M$, the number of movements.
- Next $M$ lines: A direction letter ('N', 'E', 'S', or 'W') followed by an 
  integer $\le 20$ representing the distance.

Output Format:
- A single integer representing $T$.

Sample Case 1:
Input:
3
S2
N2
S3

Output:
4

Sample Case 2:
Input:
3
S2
W15
N20

Output:
0
'''

m = int(input())
coordinates = []
coordinates.append((0,0))
dx, dy = 0, 0
for i in range(m):
    move = str(input())
    direction = move[0]
    steps = int(move[1:])
    for _ in range(steps):
        if direction == 'S':
            dy -= 1
        elif direction == 'N':
            dy += 1
        elif direction == 'W':
            dx -= 1
        else:
            dx += 1
        coordinates.append((dx, dy))
ans = 0
visited = set()
visited.add((0,0))
for coor in coordinates[1:]:
    if coor in visited:
        ans += 1
    visited.add(coor)
print(ans)