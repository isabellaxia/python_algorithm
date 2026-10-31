"""
Problem: 2. Haybale Stacking [Problem ID: 15039]

Description:
Bessie has N empty stacks numbered 1 to N, where N is an odd integer. 
She receives a sequence of K instructions, each specified as a range "A B", 
meaning she must add one haybale to each stack from index A to index B (inclusive). 
After completing all instructions, find the median height of the N stacks (the height 
of the middle stack when all stack heights are sorted in non-decreasing order).

Input:
- Line 1: Two space-separated integers 'N' (number of stacks) and 'K' (number of instructions).
- Lines 2 to K+1: Two space-separated integers 'A' and 'B' representing the inclusive 
  range of stacks for each instruction.

Output:
- A single integer representing the median height of the stacks after all instructions are applied.

Constraints:
- 1 <= N <= 1,000,000 (N is odd)
- 1 <= K <= 25,000
- 1 <= A <= B <= N
"""

n, k = map(int, input().split())
instructions = [list(map(int, input().split())) for _ in range(k)]
diff = [0] * (n + 2)
for (a, b) in instructions:
  diff[a] += 1
  diff[b + 1] -= 1
heights = []
current_height = 0
for i in range(1, n + 1):
  current_height += diff[i]
  heights.append(current_height)
median = sorted(heights)[len(heights) // 2]
print(median)