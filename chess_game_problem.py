"""
Problem: 4. Chess game [Problem ID: 7906][cite: 16]

Description:
A 4x4 chessboard contains 8 black pieces and 8 white pieces[cite: 16]. Two pieces are considered 
"neighboring" if they share a common edge[cite: 16]. In a single move, any two adjacent 
neighboring pieces can be swapped[cite: 16]. Determine the minimum number of moves needed to 
transform the initial chessboard layout into a given target layout[cite: 16].

Input:
- First 4 lines: 4 digits (1 or 0) per line representing the initial chessboard state[cite: 16].
- An empty line[cite: 16].
- Next 4 lines: 4 digits (1 or 0) per line representing the target end state[cite: 16].

Output:
- A single integer representing the minimum number of moves required to reach the target state[cite: 16].
"""

from collections import deque 
start = [list(map(int, input().strip())) for _ in range(4)]
line = input()
end = [list(map(int, input().strip())) for _ in range(4)]
startstring = ''.join(''.join(map(str, row)) for row in start)
endstring = ''.join(''.join(map(str, row)) for row in end)
visited1 = {startstring: 0}
visited2 = {endstring: 0}
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
def bfs():
  if startstring == endstring:
    return 0
  q1 = deque([(startstring)])
  q2 = deque([(endstring)])
  while q1 and q2:
    for _ in range(len(q1)):
      current = q1.popleft()
      current_list = list(current)
      for r in range(4):
        for c in range(4):
          for i in range(4):
            nr, nc = r + dx[i], c + dy[i]
            if 0 <= nr < 4 and 0 <= nc < 4:
              index1, index2 = r * 4 + c, nr * 4 + nc
              if current_list[index1] != current_list[index2]:
                current_list[index1], current_list[index2] = current_list[index2], current_list[index1]
                nextstate = ''.join(current_list)
                if nextstate in visited2:
                  return visited1[current] + 1 + visited2[nextstate]
                if nextstate not in visited1:
                  visited1[nextstate] = visited1[current] + 1
                  q1.append(nextstate)
                current_list[index1], current_list[index2] = current_list[index2], current_list[index1]
    for _ in range(len(q2)):
        current = q2.popleft()
        current_list = list(current)
        for r in range(4):
            for c in range(4):
                for i in range(4):
                    nr, nc = r + dx[i], c + dy[i]
                    if 0 <= nr < 4 and 0 <= nc < 4:
                        index1, index2 = r * 4 + c, nr * 4 + nc
                        if current_list[index1] != current_list[index2]:
                            current_list[index1], current_list[index2] = current_list[index2], current_list[index1]
                            nextstate = ''.join(current_list)
                            if nextstate in visited1:
                                return visited2[current] + 1 + visited1[nextstate]
                            if nextstate not in visited2:
                                visited2[nextstate] = visited2[current] + 1
                                q2.append(nextstate)
                            current_list[index1], current_list[index2] = current_list[index2], current_list[index1]
print(bfs())