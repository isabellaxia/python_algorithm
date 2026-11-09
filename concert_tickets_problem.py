"""
Problem: 15. Concert Tickets [Problem ID: 14021][cite: 17]

Description:
There are n concert tickets available, each with a specific price, and m customers arrive 
one after another[cite: 17]. Each customer announces the maximum price they are willing to pay, 
and they receive a ticket with the nearest possible price that does not exceed their maximum[cite: 17]. 
Once a ticket is purchased, it cannot be bought again[cite: 17]. If a customer cannot get any ticket, print -1[cite: 17].

Input:
- Line 1: Two integers 'n' (number of tickets) and 'm' (number of customers)[cite: 17].
- Line 2: 'n' integers h_1, h_2, ..., h_n representing the price of each ticket[cite: 17].
- Line 3: 'm' integers t_1, t_2, ..., t_m representing the maximum price each customer is willing to pay[cite: 17].

Output:
- For each customer, print the price they pay for their ticket, or -1 if they cannot get one[cite: 17].

Constraints:
- 1 <= n, m <= 2 * 10^5[cite: 17]
- 1 <= h_i, t_i <= 10^9[cite: 17]
"""

from bisect import bisect_right
n, m = map(int, input().split())
price = list(map(int, input().split()))
maximum = list(map(int, input().split()))
price.sort()
def binarySearch(array, target):    
    idx = bisect_right(array, target)
    if idx != 0:
      return array.pop(idx - 1)     
    return -1
for number in maximum:
    print(binarySearch(price, number))