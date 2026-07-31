"""
================================================================================
PROBLEM: A - Redstone?
================================================================================
Description:
  Steve stumbled upon a collection of n gears, where gear i has a_i teeth, and 
  he wants to arrange them into a row.

  After he arranges them, Steve will spin the leftmost gear at a speed of 1 
  revolution per second. For each of the other gears, let x be the number of 
  teeth it has, y be the number of teeth of the gear to its left, and z be the 
  speed the gear to its left spins at. Then, its speed will be (y / x) * z 
  revolutions per second.

  Steve considers the contraption satisfactory if the rightmost gear spins at 
  a speed of 1 revolution per second. Determine whether Steve can rearrange 
  the gears into a satisfactory contraption.

Input:
  - The first line contains the number of test cases t (1 <= t <= 1000).
  - For each test case:
    - The first line contains a single integer n (2 <= n <= 100) — the number of 
      gears.
    - The second line contains n integers a_1, a_2, ..., a_n (2 <= a_i <= 100) — 
      the number of teeth of each gear.

Output:
  - For each test case, print "YES" if Steve can rearrange the gears in a 
    satisfactory way, and "NO" otherwise.

Examples:
  Input:
    5
    2
    5 5
    4
    6 3 6 9
    2
    2 3
    7
    30 10 12 10 9 18
    5
    2 4 8 16 32

  Output:
    YES
    YES
    NO
    YES
    NO

Note / Mathematical Insight:
  - If the gears are arranged in order [p_1, p_2, p_3, ..., p_n], the speed of the 
    last gear simplifies telescopically:
    Speed = (a_{p_1} / a_{p_2}) * (a_{p_2} / a_{p_3}) * ... * (a_{p_{n-1}} / a_{p_n}) * 1 
          = a_{p_1} / a_{p_n}
  - Therefore, the final gear's speed depends ONLY on the first gear and the 
    last gear selected. Middle gears do not affect the final speed.
  - For the final speed to be 1, we need a_{p_1} / a_{p_n} = 1, which means 
    a_{p_1} = a_{p_n}.
  - Thus, a valid arrangement exists if and only if there are AT LEAST TWO 
    gears with the SAME number of teeth.
================================================================================
"""

t = int(input())
for _ in range(t):
    n = int(input())
    gear = list(map(int, input().split()))
    if len(set(gear)) < len(gear):
        print("YES")
    else:
        print("NO")