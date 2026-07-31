"""
================================================================================
PROBLEM: 13. Eradicate the Virus
================================================================================
Description:
  There are n viruses in a line, numbered from 1 to n from left to right. The 
  toxicity of the i-th virus is a[i].

  You want to eradicate the virus. You have k tons of anti-virus liquid, so you 
  can kill a number of viruses whose total toxicities sum to at most k.

  You have to choose a continuous segment of viruses to kill. Find the maximum 
  number of viruses you can kill.

Input:
  - The first line contains two positive integers n, k.
  - The second line contains n positive integers. The i-th one is a[i].

Output:
  - An integer which is the answer.

Sample input 1:
  5 5
  3 2 1 2 3

Sample output 1:
  3

Note:
  - 1 <= n <= 30000
  - 1 <= a[i] <= 10000
  - 1 <= k <= 1e9
================================================================================
"""

from collections import deque
n, k = map(int, input().split())
lst = list(map(int, input().split()))
q = deque()
sum = 0
max_count = 0
for x in lst:
    q.append(x)
    sum += x
    while sum > k:
        popped = q.popleft()
        sum -= popped
    if len(q) > max_count:
        max_count = len(q)
print(max_count)