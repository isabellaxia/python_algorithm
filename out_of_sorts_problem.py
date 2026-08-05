'''
C - Out of Sorts

Problem Summary:
Bessie implements bubble sort in "cow-code" to sort an array A of length N. In each pass 
of the outer while loop, a "moo" command is executed before performing adjacent swaps. 
The algorithm terminates when a full pass completes without any swaps, at which point 
the loop terminates without reaching another "moo". Given the initial array, determine 
how many times "moo" will be printed.

INPUT FORMAT (file sort.in):
- First line: integer N (1 <= N <= 100,000).
- Next N lines: array elements A[0] ... A[N-1], each an integer in the range 0 ... 10^9.
  Input elements are not guaranteed to be distinct.

OUTPUT FORMAT (file sort.out):
- Print a single integer representing the total number of times "moo" is printed.

Sample Input:
5
1
5
3
8
2

Sample Output:
4

Problem Credits: Brian Dean
'''

import sys


def main():
    try:
        sys.stdin = open("sort.in", "r")
        sys.stdout = open("sort.out", "w")
    except FileNotFoundError:
        pass

    try:
        line = input().strip()
        while not line:
            line = input().strip()
        n = int(line)

        data = []
        while len(data) < n:
            data.extend(input().split())

        datan = [(int(data[i]), i) for i in range(n)]

        datan.sort()

        ans = 0
        for i in range(n):
            val, original_idx = datan[i]
            ans = max(ans, original_idx - i + 1)

        print(ans)

    except EOFError:
        pass


if __name__ == "__main__":
    main()