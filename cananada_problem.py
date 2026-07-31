'''
Canadian Computing Competition: 2026 Stage 1, Junior #3

Ngoc and Minh devised a creative way to eat candy that comes in three different colours: red, green, and blue.

They begin by arranging some coloured candies into a line. Then, the candy at the front of Ng```python

Canadian Computing Competition: 2026 Stage 1, Junior #3

Problem Summary:
Ngoc and Minh participate in a candy-eating game using sequences of red (R), 
green (G), and blue (B) candies.

Rules of the Game:
1. The candies at the front of Ngoc's and Minh's lines are compared head-to-head.
2. Matching Colors: If both candies are the same color, both players consume 
   their respective front candy.
3. Different Colors: The winning candy remains at the front of its line, and 
   its owner eats the losing candy.
   - Red (R) beats Green (G)
   - Green (G) beats Blue (B)
   - Blue (B) beats Red (R)
4. The cycle repeats until one or both candy lines are completely empty.
5. If one player still has leftover candies when the other runs out, that player 
   eats all remaining candies in their line.

Task:
Determine the total number of candies eaten by Ngoc and Minh by the end of the game.

Input Specification:
- Line 1: A non-empty string representing Ngoc's candy line (consisting of R, G, B).
- Line 2: A non-empty string representing Minh's candy line (consisting of R, G, B).

Output Specification:
- Line 1: An integer representing the total count of candies Ngoc eats.
- Line 2: An integer representing the total count of candies Minh eats.

Sample Case:
Input:
RRR
RGBB

Output:
2
5
'''

ngoc = input().strip()
minh = input().strip()
i = 0
j = 0
ncount = 0
mcount = 0
while i < len(ngoc) and j < len(minh):
    c_ngoc = ngoc[i]
    c_minh = minh[j]
    if c_ngoc == c_minh:
        ncount += 1
        mcount += 1
        i += 1
        j += 1
    elif (c_ngoc == 'R' and c_minh == 'G') or (c_ngoc == 'G' and c_minh == 'B') or (c_ngoc == 'B' and c_minh == 'R'):
        ncount += 1
        j += 1
    else:
        mcount += 1
        i += 1
if i < len(ngoc):
    ncount += len(ngoc) - i
if j < len(minh):
    mcount += len(minh) - j
print(ncount)
print(mcount)