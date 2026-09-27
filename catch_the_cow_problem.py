"""
Problem: 2. Catch the Cow [Problem ID: 8115][cite: 14]

Description:
Farmer John starts at point N on a 1D number axis and wants to reach a stationary cow 
located at point K[cite: 14]. In each minute, Farmer John can perform one of three moves[cite: 14]:
- Walk left: Move from position X to X - 1[cite: 14]
- Walk right: Move from position X to X + 1[cite: 14]
- Teleport: Move from position X to 2 * X[cite: 14]

Determine the minimum time (in minutes) required for Farmer John to reach point K[cite: 14].

Input:
- A single line containing two space-separated integers, N and K[cite: 14].

Output:
- A single integer representing the minimum time (in minutes) to catch the cow[cite: 14].

Constraints:
- 0 <= N <= 100,000[cite: 14]
- 0 <= K <= 100,000[cite: 14]
"""

from collections import deque 
n, k = map(int, input().split())
visited = [False] * 100001
def bfs(n, k):
  queue = deque([(n, 0)])
  visited[n] = True 
  while queue:
    position, time = queue.popleft()
    if position == k:
      return time 
    for next in (position - 1, position + 1, position * 2):
      if 0 <= next <= 100000 and not visited[next]:
        visited[next] = True 
        queue.append((next, time + 1))
print(bfs(n, k))