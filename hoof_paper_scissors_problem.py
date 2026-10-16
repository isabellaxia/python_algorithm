"""
Problem: 14. Hoof, Paper, Scissors [Problem ID: 15298][cite: 15]

Description:
Bessie plays N games of "Hoof, Paper, Scissors" against Farmer John, whose sequence of gestures 
is completely known in advance[cite: 15]. The rules follow standard rock-paper-scissors logic: Hoof (H) 
beats Scissors (S), Scissors (S) beats Paper (P), and Paper (P) beats Hoof (H)[cite: 15]. Bessie is lazy 
and will switch her chosen gesture at most once across all N games[cite: 15]. Determine the maximum 
number of games Bessie can win[cite: 15].

Input:
- First line: An integer 'N' representing the number of games[cite: 15].
- Next N lines: A single character ('H', 'P', or 'S') representing Farmer John's gesture for each game[cite: 15].

Output:
- A single integer representing the maximum number of games Bessie can win given at most one gesture switch[cite: 15].

Constraints:
- 1 <= N <= 100,000[cite: 15]
"""

n = int(input())
fjmoves = []
for _ in range(n):
  w = input()
  fjmoves.append(w)
winh = [0] * (n + 1)
winp = [0] * (n + 1)
wins = [0] * (n + 1)
for i in range( 1, n + 1):
  move = fjmoves[i - 1]
  winh[i] = winh[i - 1] + (1 if move == 'S' else 0)
  winp[i] = winp[i - 1] + (1 if move == 'H' else 0)
  wins[i] = wins[i - 1] + (1 if move == 'P' else 0)
maxwins = 0
gestures = [winh, winp, wins]
for x in range(n + 1):
  for g1 in gestures:
    for g2 in gestures:
      wins = g1[x] + (g2[n] - g2[x])
      if wins > maxwins:
        maxwins = wins
print(maxwins)