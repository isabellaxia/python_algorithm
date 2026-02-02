'''
Xcamp problem: https://learn.x-camp.org/ac/contest/74700C5A20007C807934EE/problem/6810

The Core Rules:
You must spend exactly n coins to buy exactly n birds. 
Given the following prices: 
Rooster: 5 coins
Hen: 3 coins
Chicks: 1 coin for every 3 chicks
The Mathematical Constraints:
To solve this, you need to find all non-negative integer solutions for these two equations:
Quantity: x + y + z = n
Cost: 5x + 3y + 1/3z = n
Key Challenge:
Variable Scale: Unlike the traditional puzzle where n=100, this version allows n to be as large as 5,000,000.
Efficiency: Because of the high input limit, a simple nested loop will be too slow. 
You must use a more efficient linear or constant-time approach by simplifying the equations to find the valid range for a single variable.
'''


n = int(input())
count = 0
for r in range(n // 5):
    h = (n - 7 * r) // 4
    c = n - r - h
    if h >= 0:
        if r + h + c == n and c % 3 == 0 and r * 5 + h * 3 + c // 3 == n:
            count += 1
print(count)