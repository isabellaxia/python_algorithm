"""
Problem: 12. String Variation [Problem ID: 3808]

Description:
Given two strings A and B, along with up to 6 transformation rules of the form 
(A_i -> B_i), determine the minimum number of steps required to convert string A 
into string B. In each step, any occurrence of substring A_i in string A can be 
replaced with string B_i.

Input:
- First line: Two strings, A and B.
- Subsequent lines: Pairs of strings (A_i, B_i) representing transformation rules. 
  Reading continues until end-of-file (EOF).

Output:
- If string A can be converted into string B in 10 or fewer steps, output the 
  minimum number of steps required.
- Otherwise, output "NO ANSWER!".

Constraints:
- Maximum length of all strings is 20.
- Maximum number of transformation rules is 6.
"""

from collections import deque 
start, end = input().split()
words = []
while True:
    try:
        word = input().split()
        if not word:
            break 
        if word not in words:
            words.append(word)
    except EOFError:
        break
def bfs():
    if start == end:
        return 0
    qstart = deque([(start, 0)])
    qend = deque([(end, 0)])
    visitedstart = {start: 0}
    visitedend = {end: 0}
    while qstart and qend:
        if qstart[0][1] + qend[0][1] >= 10:
            break
        if len(qstart) <= len(qend):
            for i in range(len(qstart)):
                nextword, steps = qstart.popleft()
                if steps >= 10:
                    continue 
                for word in words:
                    position = nextword.find(word[0])
                    while position != -1:
                        newword = nextword[:position] + word[1] + nextword[position + len(word[0]):]
                        if newword in visitedend:
                            total = steps + 1 + visitedend[newword]
                            if total <= 10:
                                return total 
                        if newword not in visitedstart:
                            visitedstart[newword] = steps + 1
                            qstart.append((newword, steps + 1))
                        position = nextword.find(word[0], position + 1)
        else:
            for j in range(len(qend)):
                nextword, steps = qend.popleft()
                if steps >= 10:
                    continue 
                for word in words:
                    position = nextword.find(word[1])
                    while position != -1:
                        newword = nextword[:position] + word[0] + nextword[position + len(word[1]):]
                        if newword in visitedstart:
                            total = steps + 1 + visitedstart[newword]
                            if total <= 10:
                                return total
                        if newword not in visitedend:
                            visitedend[newword] = steps + 1
                            qend.append((newword, steps + 1))
                        position = nextword.find(word[1], position + 1)
    return "NO ANSWER!"
print(bfs())