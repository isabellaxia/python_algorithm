'''
EGOI 2024 Day 1 Tasks - A. Infinite Race

Problem Summary:
Every year, there is a marathon in Eindhoven on a running track. Participant 0 (Anika) 
starts right after the finish line, with all other participants (1 to N - 1) positioned 
ahead of her on the track. Anika keeps track of events where she overtakes someone 
(x_i > 0) or someone overtakes her (x_i < 0). Given a sequence of Q overtaking events, 
determine the minimum number of times Anika must have crossed the finish line.

Input Specification:
- The first line contains an integer N (2 <= N <= 200,000), the number of participants.
- The second line contains an integer Q (1 <= Q <= 200,000), the number of events.
- The next Q lines each contain an integer x_i (1 <= x_i <= N - 1 or -(N - 1) <= x_i <= -1).
  * If x_i > 0: Anika overtook participant x_i.
  * If x_i < 0: Participant -x_i overtook Anika.

Output Specification:
- Output a single integer representing the minimum number of times Anika must have 
  crossed the finish line.

Sample Input 1:
4
5
-2
2
1
-3
2

Sample Output 1:
1

Sample Input 2:
2
4
1
1
1
1

Sample Output 2:
3

Sample Input 3:
2
5
1
-1
1
-1
-1

Sample Output 3:
0

Sample Input 4:
200000
7
199999
199999
1
199999
55
199999
55

Sample Output 4:
3

Sample Input 5:
3
6
1
2
2
2
1
1

Sample Output 5:
3
'''

N = int(input())
Q = int(input())

behind = set()
laps = 0

for i in range(Q):
    event = int(input())

    if event > 0:
        person = event
        if person in behind:
            laps += 1
            behind.clear()

        behind.add(person)
    else:
        person = -event
        behind.discard(person)

print(laps)