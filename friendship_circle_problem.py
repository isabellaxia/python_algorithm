"""
Problem: 14. Friendship Circle [Problem ID: 9561]

Description:
Given n students and their direct friendships represented as an n x n adjacency matrix M,
where M[i][j] = 1 indicates a direct friendship between student i and student j. 
Friendship is transitive (if A is friends with B and B with C, then A is friends with C). 
A social circle is a group of students directly or indirectly connected. Compute the total 
number of distinct social circles (connected components).

Input:
- First line: An integer 'n' representing the number of students.
- Next n lines: An n x n matrix of integers (0 or 1), where 1 represents direct friendship.

Output:
- A single integer representing the total number of social circles.

Constraints:
- 1 <= n <= 200
"""

from collections import deque 
n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
visited = [False] * n
def bfs(start):
  queue = deque([(start)])
  visited[start] = True
  while queue:
    current = queue.popleft()
    for i in range(n):
      if matrix[current][i] == 1 and not visited[i]:
        visited[i] = True 
        queue.append(i)
count = 0
for student in range(n):
  if not visited[student]:
    bfs(student)
    count += 1
print(count)