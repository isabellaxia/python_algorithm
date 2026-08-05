'''
EGOI 2025 Day 1 Tasks - A. Gift Boxes

Problem Summary:
There are N contestants standing in a row, indexed from 0 to N - 1. Each contestant 
belongs to a team represented by an integer from 0 to T - 1. Each team can receive 
at most one gift box. The organizers plan to pause the gift-giving process exactly 
once, skipping a single contiguous range of contestants [l, r] (where 0 <= l <= r <= N - 1).

The objective is to maximize the number of distinct teams receiving a gift box while 
ensuring no team receives more than one gift box. Subject to maximizing the number of 
teams, the number of skipped contestants (r - l + 1) must be minimized.

Input Specification:
- The first line contains two integers, T and N (1 <= T < N <= 500,000), representing 
  the number of teams and the total number of contestants in the row.
- The second line contains N space-separated integers, a_i (0 <= a_i <= T - 1), 
  specifying the team assignment of contestant i. Every integer between 0 and T - 1 
  appears at least once.

Output Specification:
- Output two integers, l and r, representing the 0-based indices of the first and 
  last contestant in the skipped segment. If there are multiple valid optimal 
  solutions, output any one of them.

Sample Input 1:
4 5
1 3 0 2 3

Sample Output 1:
1 1

Sample Input 2:
3 6
1 0 2 2 1 0

Sample Output 2:
0 2

Sample Input 3:
4 8
0 2 0 1 2 1 3 3

Sample Output 3:
2 6

Sample Input 4:
3 6
1 1 2 0 1 0

Sample Output 4:
0 3

Sample Input 5:
4 6
0 1 2 0 3 2

Sample Output 5:
2 3

Sample Input 6:
5 13
3 3 3 1 2 0 3 3 2 1 4 1 0

Sample Output 6:
1 9
'''

import sys

def solve():
    first_line = sys.stdin.readline().split()
    if not first_line:
        return
    T = int(first_line[0])
    N = int(first_line[1])
    a = [int(x) for x in sys.stdin.readline().split()]

    seen = [False] * T
    p = -1
    for i in range(N):
        if seen[a[i]]:
            break
        seen[a[i]] = True
        p = i #prefix limit

    seen = [False] * T
    s = N
    for i in range(N - 1, -1, -1):
        if seen[a[i]]:
            break
        seen[a[i]] = True
        s = i #suffix limit

    suff_freq = [0] * T #right group
    pref_freq = [0] * T #left group
    for i in range(p + 1):
        pref_freq[a[i]] += 1

    best_len = N + 1
    best_l, best_r = 0, N - 1

    r = N - 1 #end of skipped section

    for i in range(p, -2, -1):
        l = i + 1 #start of skipped section

        while r >= s and pref_freq[a[r]] == 0 and suff_freq[a[r]] == 0:
            suff_freq[a[r]] += 1
            r -= 1

        current_len = r - l + 1
        if current_len < best_len:
            best_len = current_len
            best_l, best_r = l, r

        if i >= 0:
            pref_freq[a[i]] -= 1

    print(f"{best_l} {best_r}")


if __name__ == "__main__":
    solve()