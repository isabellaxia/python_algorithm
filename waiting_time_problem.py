"""
================================================================================
PROBLEM: 15. Waiting Time
================================================================================
Description:
  There are n people standing in a line that want to buy tickets. One by one they 
  will be served by the ticket window and get their chance to make a purchase. 
  Unfortunately, the machine at the window is broken and each customer is only 
  allowed to buy 1 ticket at a time. Each person will take precisely 1 second 
  to purchase a ticket. Once they finish at the window they will instantaneously 
  jump to the end of the line to purchase their next ticket if needed. If they 
  have finished buying the tickets they need, they will leave the line.

  Given a list of n people, where index 0 is the first person in line and index 
  n - 1 is the last person in line, and a list representing the number of tickets 
  that each person wants to purchase, find the amount of time it will take for 
  the person at position k to finish buying tickets.

Input:
  - The first line contains two integers, n and k that represent the number of 
    people in line and the specific index of the person we wish to check how 
    long it takes them to buy their tickets.
  - The next line contains n space separated integers, representing the number 
    of tickets each person in line would like to purchase.

Output:
  - One integer representing the amount of time it will take the person at 
    position k to finish buying all their tickets.

Sample Input:
  4 0
  4 1 1 1

Sample Output:
  7

Constraints & Notes:
  - 1 <= n <= 100
  - Reasoning: Each person in line will be served for 1 ticket, but only the person 
    at index 0 will return to the line. This person will buy the remaining 3 tickets 
    needed. 4 + 3 = 7.
================================================================================
"""

from collections import deque
n, k = map(int, input().split())
people = list(map(int, input().split()))
queue = deque((i, people[i]) for i in range(n))
total_time = 0
while queue:
  person_index, remaining_tickets = queue.popleft()
  total_time += 1
  remaining_tickets -= 1
  if person_index == k and remaining_tickets == 0:
    print(total_time)
  if remaining_tickets > 0:
    queue.append((person_index, remaining_tickets))