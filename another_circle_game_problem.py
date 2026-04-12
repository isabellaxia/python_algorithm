"""
Problem: 9. Another Circle Game Problem [ID: 23009]

Description:
    N cows stand in a circle, indexed 1 to N clockwise. A game is played for 
    N-1 rounds until only one cow remains. In each round:
    1. The cow with the lowest index currently in the circle holds a haybale.
    2. The haybale moves clockwise M-1 times to subsequent cows.
    3. The cow holding the haybale at the end of these moves is removed.
    
    The task is to find the winning cow's index for every possible starting 
    number of cows i, where i ranges from 1 to X.

Input:
    - T: Number of test cases (1 <= T <= 1000).
    - For each test case: Two integers M and X (1 <= M <= 10^9, 1 <= X <= 10^5).
    - Constraint: The sum of X over all test cases does not exceed 5 * 10^5.

Output:
    For each test case, output X integers W_1, W_2, ..., W_X, where W_i is 
    the index of the winning cow if the game started with i cows.

Example:
    Input:
    2
    2 3
    11 3
    Output:
    1 1 1
    1 2 3

Technical Constraints:
    - Time Limit: 1000ms
    - Memory Limit: 262144kB
    - Hint: This is a variation of the Josephus Problem.
"""

def circleGame(m, n):
    if memo[n] != -1:
      return memo[n]
    temp = circleGame(m, n-1)
    if temp <= (m-1)% n:
        memo[n] = temp
    else:
        memo[n] = temp + 1
    return memo[n]
t = int(input())
for _ in range(t):
    m, x = map(int, input().split())
    memo = [0 if i == 0 else 1 if i == 1 else m - 1 if i >= m-1 else -1 for i in range(x+1)]
    for i in range(1, x + 1):
        print(circleGame(m, i), end=" ")
    print()