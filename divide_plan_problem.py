"""
Module for solving the 'Divide Plane' geometry problem.

Problem Summary:
----------------
Determine the maximum number of regions $n$ lines can divide a plane into, 
given the specific constraint that $p$ of those lines intersect at a single 
common point.

Key Logic:
----------
1.  **Initial Configuration ($p$ lines):** When $p$ lines intersect at exactly one point, they divide the plane 
    into exactly $2p$ regions.
    
    

[Image of lines intersecting at a single point]


2.  **Incremental Addition ($n - p$ lines):** To maximize the total regions, each subsequent line (from $p+1$ to $n$) 
    must intersect all existing lines at unique points (no three lines 
    meeting at a point, other than the original $p$ lines).
    - The $(k)$-th line added to a plane already containing $(k-1)$ lines 
      adds exactly $k$ new regions.

3.  **Mathematical Formula:**
    The total number of regions $R$ is calculated as:
    $$R = 2p + \sum_{i=p+1}^{n} i$$
    Which simplifies using the sum of arithmetic progression:
    $$R = 2p + \frac{n(n+1)}{2} - \frac{p(p+1)}{2}$$

Constraints:
------------
- Total lines: $n \le 500$
- Concurrent lines: $2 \le p \le n$
- Time Limit: 1000ms
- Memory Limit: 131072kB

Example:
--------
Input: 12 5
- Regions from 5 concurrent lines: $2 \times 5 = 10$
- Regions added by lines 6 through 12: $6 + 7 + 8 + 9 + 10 + 11 + 12 = 63$
- Total: $10 + 63 = 73$
"""

n, p = map(int, input().split())
def plane(n, p):
    if p <= 0:
        return 1 
    elif n == p:
        return 2 * p
    else:
        return plane(n - 1, p) + n
print(plane(n, p))