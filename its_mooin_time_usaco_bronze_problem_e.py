"""
================================================================================
PROBLEM: It's Mooin' Time
================================================================================
Description:
  Farmer John is trying to describe his favorite USACO contest to Elsie. The contest 
  is defined as an array of N (1 <= N <= 10^6) integers a_1, a_2, ..., a_N (1 <= a_i <= N). 

  Farmer John defines a moo as an array of three integers where the second integer 
  equals the third but not the first ( pattern: x, y, y where x != y ). A moo is 
  said to occur in the contest if it is possible to remove integers from the array 
  until only the moo remains (i.e., a subsequence of length 3 matching (x, y, y)).

  As Bessie allegedly "mooed all over the contest", help Elsie count the number of 
  distinct moos that occur in the contest! Two moos are distinct if they do not 
  consist of the same integers in the same order.

INPUT FORMAT (input arrives from the terminal / stdin):
  - The first line contains N.
  - The second line contains N space-separated integers a_1, a_2, ..., a_N.

OUTPUT FORMAT (print output to the terminal / stdout):
  - Output the number of distinct moos that occur in the contest.

  **Note that the large size of integers involved in this problem may require 
  the use of 64-bit integer data types (e.g., a "long" in Java, a "long long" in C/C++).**

Input Example:
  6
  1 2 3 4 4 4

Output Example:
  3

Explanation:
  This contest has three distinct moos: "1 4 4", "2 4 4", and "3 4 4".

SCORING:
  - Inputs 2-4: N <= 10^2
  - Inputs 5-7: N <= 10^4
  - Inputs 8-11: No additional constraints
================================================================================
"""

n = int(input())
seen = set()
array = list(map(int, input().split()))
index = [[] for _ in range(n + 1)]
distinctnum = [0] * (n + 1)
c = 0
for i in range(n):
    distinctnum[i] = len(seen)
    b = array[i]
    seen.add(b)
    index[b].append(i)
for x in index:
    if len(x) >= 2:
        c += distinctnum[x[-2]] - (1 if len(x) > 2 else 0)
print(c)