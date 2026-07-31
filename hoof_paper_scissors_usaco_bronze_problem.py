"""
================================================================================
PROBLEM: Hoof Paper Scissors Minus One
================================================================================
Description:
  In a game of Hoof Paper Scissors, Bessie and Elsie can put out one of N 
  (1 <= N <= 3000) different hoof symbols labeled 1...N, each corresponding to a 
  different material. There is a matrix describing how the materials interact:
  - 'W': symbol i wins against symbol j
  - 'L': symbol i loses against symbol j
  - 'D': symbols draw against each other

  In Hoof Paper Scissors Minus One, Bessie and Elsie each put out two symbols (one 
  with each hoof). After observing all four symbols, each chooses one of her two 
  symbols to play. The outcome is decided by standard Hoof Paper Scissors rules.

  Given M (1 <= M <= 3000) symbol combinations that Elsie plans to play, find 
  how many different symbol combinations (ordered pairs (L, R)) Bessie can choose 
  that guarantee a win against Elsie. A choice guarantees a win if Bessie can 
  always pick one of her two symbols that beats both of Elsie's possible choices 
  (or adapts dynamically after observing Elsie's choices).

INPUT FORMAT (input arrives from the terminal / stdin):
  - The first line contains N and M.
  - The next N lines define the lower triangle of the matrix: the i-th line contains 
    i characters a_{i,1} a_{i,2} ... a_{i,i} where each character is in {'D', 'W', 'L'}.
    It is guaranteed that a_{i,i} = 'D'.
  - The next M lines each contain two integers s1, s2 (1 <= s1, s2 <= N), representing 
    Elsie's symbol combination for that game.

OUTPUT FORMAT (print output to the terminal / stdout):
  - Output M lines, where the i-th line contains the number of symbol combinations 
    guaranteeing that Bessie can beat Elsie in the i-th game.

Example Input:
  3 3
  D
  WD
  LWD
  1 2
  2 3
  1 1

Example Output:
  0
  0
  5

SCORING:
  - Inputs 2-6: N, M <= 100
  - Inputs 7-12: No additional constraints
================================================================================
"""

def main():
    n, m = map(int, input().split())
    win = [set() for _ in range(n + 1)]
    for i in range(1, n + 1):
        row = input().strip()
        for j in range(1, i + 1):
            char = row[j - 1]
            if char == 'W':
                win[j].add(i)
            elif char == 'L':
                win[i].add(j)    
    results = []
    for _ in range(m):
        s1, s2 = map(int, input().split())
        shared = win[s1].intersection(win[s2])
        share = len(shared)
        temp = n * n - (n - share) * (n - share)
        results.append(temp)
    for x in results:
        print(x)
main()