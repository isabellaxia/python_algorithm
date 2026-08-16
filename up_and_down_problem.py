"""
Problem: 12. UP and DOWN (Elevator BFS)
---------------------------------------
Goal:
    Find the minimum number of button presses (UP/DOWN) to travel from floor A 
    to floor B in an N-story building.

Approach:
    1. Model the floors as a graph where each floor i is a node.
    2. Directed edges exist from floor i to:
       - Up: i + K[i]  (valid if <= N)
       - Down: i - K[i] (valid if >= 1)
    3. Since each button press represents an unweighted edge of length 1, 
       Breadth-First Search (BFS) is optimal to find the shortest path.
    4. Keep track of visited floors to avoid infinite loops and re-processing.

Complexity:
    - Time Complexity: O(N) per test case (each floor visited at most once).
    - Space Complexity: O(N) for queue and visited tracking array.
"""

from collections import deque
while True:
    line = input().split()
    if line[0] == '0':
        break
    floors = int(line[0])
    startfloor = int(line[1])
    endfloor = int(line[2])
    movement = list(map(int, input().split()))
    movement.insert(0, 0)
    visited = [False] * (floors + 1)
    presses = [-1] * (floors + 1)
    def bfs(startfloor):
        queue = deque()
        queue.append(startfloor)
        visited[startfloor] = True
        presses[startfloor] = 0
        while queue:
            currentfloor = queue.popleft()
            upneighbor = currentfloor + movement[currentfloor]
            if (upneighbor <= floors and visited[upneighbor] == False):
                presses[upneighbor] = presses[currentfloor] + 1
                visited[upneighbor] = True
                queue.append(upneighbor)
            downneighbor = currentfloor - movement[currentfloor]
            if downneighbor > 0 and visited[downneighbor] == False:
                presses[downneighbor] = presses[currentfloor] + 1
                visited[downneighbor] = True
                queue.append(downneighbor)
    bfs(startfloor)
    print(presses[endfloor])