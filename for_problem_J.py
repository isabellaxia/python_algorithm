'''
J - for

Problem Summary:
In Hoof Paper Scissors Minus One, there are N different hoof symbols (1 to N). Between any two 
symbols, one wins and one loses, or they draw. Each cow chooses a combination of two symbols 
(L, R) played with their left and right hooves. After seeing all four chosen symbols, each cow 
selects one of their two symbols to play. 

A symbol combination (L_B, R_B) for Bessie results in a guaranteed win against Elsie's combination 
(s_1, s_2) if Bessie can choose at least one of her two symbols that beats both s_1 and s_2, OR 
Bessie can pick a symbol that beats s_1 for whenever Elsie chooses s_1 AND a symbol that beats s_2 
for whenever Elsie chooses s_2 (i.e., Bessie's choice can react to Elsie's choice, or force a win 
regardless).

Given N, the matrix of outcomes between symbols, and M games specifying Elsie's symbol combinations 
(s_1, s_2), calculate the number of symbol combinations (L, R) for Bessie that guarantee a win 
for each game.

INPUT FORMAT (input arrives from the terminal / stdin):
- First line: two integers N and M (1 <= N, M <= 3000).
- Next N lines: line i contains i characters a_{i,1} a_{i,2} ... a_{i,i} where a_{i,j} in {'D', 'W', 'L'}.
  * 'D' means draw, 'W' means symbol i wins against symbol j, 'L' means symbol i loses to symbol j.
  * It is guaranteed that a_{i,i} = 'D'.
- Next M lines: two space-separated integers s_1, s_2 (1 <= s_1, s_2 <= N) representing Elsie's combination.

OUTPUT FORMAT (print output to the terminal / stdout):
- Output M lines, where the i-th line contains the number of symbol combinations for Bessie 
  guaranteeing a win against Elsie in the i-th game.

Sample Input:
3 3
D
WD
LWD
1 2
2 3
1 1

Sample Output:
0
0
5

Constraints & Scoring:
- Time Limit: 3.0 seconds (1.5x default).
- Inputs 2-6: N, M <= 100
- Inputs 7-12: No additional constraints (1 <= N, M <= 3000).

Problem Credits: Suhas Nagar
'''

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