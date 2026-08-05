'''
E - student

Problem Summary:
Farmer John defines a "moo" as an ordered triple of integers (x, y, y) where x != y. 
A moo occurs in a contest array a_1, a_2, ..., a_N if it appears as a subsequence of length 3 
in the array. Two moos are distinct if they differ in the values or order of their elements. 
The task is to count the total number of distinct moos that occur in the contest.

Input Format:
- First line: integer N (1 <= N <= 10^6).
- Second line: N space-separated integers a_1, a_2, ..., a_N (1 <= a_i <= N).

Output Format:
- Output the number of distinct moos that occur in the contest as a single integer.

Sample Input:
6
1 2 3 4 4 4

Sample Output:
3

Explanation:
The distinct moos present as subsequences are (1, 4, 4), (2, 4, 4), and (3, 4, 4).

Scoring / Constraints:
- Subtasks for N <= 10^2, N <= 10^4, and full constraints N <= 10^6.
- Requires 64-bit integer types for counting where applicable.

Problem Credits: Benjamin Qi
'''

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