"""
Problem: 13. Word Ladder [Problem ID: 12608]

Description:
Given a dictionary containing N words, a start word, and a target word, find the minimum
number of steps required to transform the start word into the target word. Each step 
consists of deleting, adding, or modifying a single character in the current word, provided
the resulting word exists in the dictionary.

Input:
- Line 1: The start word.
- Line 2: The target word.
- Line 3: An integer N, the number of words in the dictionary (1 <= N <= 100).
- Next N lines: Words present in the dictionary.

Output:
- A single integer representing the minimum number of steps to reach the target word.
- Output -1 if the target word cannot be reached.
"""

from collections import deque
start = input()
end = input()
n = int(input())
words = []
for i in range(n):
    line = input()
    words.append(line)
def onestepaway(nextword, word):
    count = 0
    lengthdifference = abs(len(nextword) - len(word))
    if lengthdifference > 1:
        return False
    if lengthdifference == 0:
        for i in range(len(nextword)):
            if nextword[i] != word[i]:
                count += 1
        if count == 1:
            return True
        else:
            return False
    if lengthdifference == 1:
        if len(nextword) > len(word):
            short, long = 0, 0
            mismatch = 0
            while short < len(word) and long < len(nextword):
                if word[short] == nextword[long]:
                    short += 1
                    long += 1
                else:
                    long += 1
                    mismatch += 1
                if mismatch > 1:
                    return False
            if long < len(nextword):
                mismatch += 1
            return mismatch <= 1
        else:
            short, long = 0, 0
            mismatch = 0
            while short < len(nextword) and long < len(word):
                if nextword[short] == word[long]:
                    short += 1
                    long += 1
                else:
                    long += 1
                    mismatch += 1
                if mismatch > 1:
                    return False
            if long < len(word):
                mismatch += 1
            return mismatch <= 1
        
def bfs():
    if start == end:
        return 0
    if onestepaway(start, end):
        return 1
    qstart = deque([(start, 0)])
    qend = deque([(end, 0)])
    visitedstart = {start: 0}
    visitedend = {end: 0}
    while qstart and qend:
        if len(qstart) <= len(qend):
            for i in range(len(qstart)):
                nextword, steps = qstart.popleft()
                for word in words:
                    if onestepaway(nextword, word):
                        if word in visitedend:
                            return steps + 1 + visitedend[word]
                        elif word not in visitedstart:
                            visitedstart[word] = steps + 1
                            qstart.append((word, steps + 1))
        else:
            for j in range(len(qend)):
                nextword, steps = qend.popleft()
                for word in words:
                    if onestepaway(nextword, word):
                        if word in visitedstart:
                            return steps + 1 + visitedstart[word]
                        elif word not in visitedend:
                            visitedend[word] = steps + 1
                            qend.append((word, steps + 1))
    return -1
print(bfs())