"""
Module for solving the classic 'Hanoi Tower' recursive problem.

Problem Summary:
----------------
Move a stack of N discs from pillar 1 to pillar 3 using pillar 2 as auxiliary,
following the rules of Brahma: 
1. Only one disc can be moved at a time.
2. A larger disc can never be placed on top of a smaller disc.

Recursive Logic:
----------------
To move N discs from 'source' to 'target' using 'auxiliary':
1. Move the top N-1 discs from 'source' to 'auxiliary'.
2. Move the largest (bottom) disc directly from 'source' to 'target'.
3. Move the N-1 discs from 'auxiliary' to 'target'.

The total number of steps required is always 2^N - 1.

Output Format:
--------------
- Each step as "source->destination" (e.g., "1->3").
- A final line "tot=m" where m is the total step count.

Constraints:
------------
- Time Limit: 1s; Memory Limit: 256MB.
- Pillars must be represented as 1, 2, and 3.
"""

def tower_of_hanoi(n, start, end, middle):
    if n == 1:
        print(f"{start}->{end}")
        return
    tower_of_hanoi(n - 1, start, middle, end)
    print(f"{start}->{end}")
    tower_of_hanoi(n - 1, middle, end, start)
def tower(n):
    if n == 1:
        return 1
    return 2*tower(n-1)+1
n = int(input())
tower_of_hanoi(n, '1', '3', '2')
hi = tower(n)
print(f"tot={hi}")