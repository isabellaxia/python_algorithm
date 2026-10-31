"""
Problem: 3. Why Did the Cow Cross the Road II [Problem ID: 15285][cite: 18]

Description:
A road has N crosswalks numbered 1 to N, each equipped with an electric crossing signal[cite: 18]. 
An electrical storm has damaged B of these signals[cite: 18]. Determine the minimum number of damaged 
signals that Farmer John needs to repair so that there exists at least one contiguous block of 
K working signals along the road[cite: 18].

Input:
- Line 1: Three space-separated integers 'N' (total crosswalks), 'K' (required contiguous working signals), 
  and 'B' (number of damaged signals)[cite: 18].
- Next B lines: Each line contains a single integer representing the ID number (1-based index) of a damaged signal[cite: 18].

Output:
- A single integer representing the minimum number of signals to repair[cite: 18].

Constraints:
- 1 <= N <= 100,000[cite: 18]
- 1 <= B, K <= N[cite: 18]
"""

n, k, b = map(int, input().split())
broken = [int(input()) for _ in range(b)]
signals = [0] * (n + 1)
for id in broken:
  signals[id] = 1
left = 0
answer = 0
current = 0
right = 0
for right in range(1, k + 1):
  current += signals[right]
answer = current
for right in range(k + 1, n + 1):
  current += signals[right]
  current -= signals[right - k]
  if current < answer:
    answer = current
print(answer)