"""
Problem: 12. Pouring Wine (3-Cup Water Jug Problem / State Space BFS)
---------------------------------------------------------------------
Goal:
    Given three cups with capacities (V1, V2, V3) where V1 is initially full and 
    V2, V3 are empty, determine if the total volume V1 can be split evenly into 
    two cups (i.e., two cups each contain V1 / 2, and the third is empty).
    Output the minimum number of pour steps required, or "NO" if impossible.

Rules:
    - Pouring from cup A to cup B continues until cup A becomes empty OR cup B becomes full.
    - An even split is only possible if V1 is even. If V1 is odd, immediately output "NO".

Approach:
    1. Represent each state as a tuple of current wine amounts: (c1, c2, c3).
    2. Start BFS from the initial state (V1, 0, 0) with step count 0.
    3. Target Condition: Any state where two cups equal V1 / 2 and the remaining cup is 0
       (e.g., (V1/2, V1/2, 0), (V1/2, 0, V1/2), or (0, V1/2, V1/2)).
    4. For the current state (c1, c2, c3), generate all 6 possible directed pour operations:
       - (1 -> 2), (1 -> 3), (2 -> 1), (2 -> 3), (3 -> 1), (3 -> 2).
       - Pour amount: `pour = min(from_cup, to_capacity - to_cup)`.
    5. Maintain a 3D visited boolean array or hash set `visited[c1][c2][c3]` to avoid cycles.
    6. Return the step count as soon as the target condition is met. If the queue empties 
       without reaching the target, output "NO".

Complexity:
    - Time Complexity: O(V1 * V2 * V3) — at most 150^3 states visited (in practice far fewer).
    - Space Complexity: O(V1 * V2 * V3) — for the visited tracking array and BFS queue.
"""

from collections import deque 
v1, v2, v3 = map(int, input().split())
def bfs():
  queue = deque([(v1, 0, 0, 0)])
  visited = set([(v1, 0, 0)])
  if v1 % 2 != 0:
    print("NO")
    return
  target = v1 // 2
  caps = [v1, v2, v3]
  while queue:
    a, b, c, steps = queue.popleft()
    cups = [a, b, c]
    if cups.count(target) == 2 and cups.count(0) == 1:
      print(steps)
      return 
    for i in range(3):
      for j in range(3):
        if i != j:
          pour = min(cups[i], caps[j] - cups[j])
          if pour > 0:
            next = list(cups) 
            next[i] -= pour
            next[j] += pour
            state = tuple(next)
            if state not in visited:
              visited.add(state)
              queue.append((*state, steps + 1))
  print("NO")
bfs()            