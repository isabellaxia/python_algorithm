'''
A - Lonely Photo

Problem Summary:
Farmer John has N cows (3 <= N <= 5 * 10^5) in a line, each designated as 'G' (Guernsey) 
or 'H' (Holstein). He evaluates all contiguous substrings of length at least 3. 
A photo (substring) is considered "lonely" if it contains exactly one 'G' or exactly one 'H'. 
The task is to compute the total number of lonely photos.

Input Format:
- First line: integer N.
- Second line: a string of N characters ('G' or 'H').

Output Format:
- A single integer representing the total number of lonely photos.

Sample Input:
5
GHGHG

Sample Output:
3

Constraints & Scoring:
- Subtasks with N <= 50, N <= 5000, and full constraints N <= 5 * 10^5.
- The total count may exceed the maximum value of a 32-bit signed integer (64-bit integer required).
'''

import sys

def solve():
    line1 = sys.stdin.readline().strip()
    if not line1:
        return
    n = int(line1)

    s = sys.stdin.readline().strip()

    runs = []
    curr_len = 0
    for i in range(n):
        curr_len += 1
        if i == n - 1 or s[i] != s[i + 1]:
            runs.append(curr_len)
            curr_len = 0

    ans = 0
    num_runs = len(runs)

    for i in range(num_runs):
        if runs[i] == 1:
            left_count = runs[i - 1] if i > 0 else 0
            right_count = runs[i + 1] if i < num_runs - 1 else 0

            both = left_count * right_count
            left_only = max(0, left_count - 1)
            right_only = max(0, right_count - 1)

            ans += both + left_only + right_only
        else:
            if i > 0:
                ans += max(0, runs[i - 1] - 1)
            if i < num_runs - 1:
                ans += max(0, runs[i + 1] - 1)

    print(ans)

if __name__ == "__main__":
    solve()
