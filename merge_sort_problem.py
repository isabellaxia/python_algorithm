"""
Problem: 13. Merge Sort

Description:
    Implement the Merge Sort algorithm to sort a provided list of 
    integers in ascending order.

Input:
    - n: The number of integers in the list.
    - A list of n space-separated integers.

Output:
    - n space-separated integers in ascending (sorted) order.

Example:
    Input:
    5
    5 2 1 4 3
    Output: 1 2 3 4 5

Technical Constraints:
    - Time Limit: 2000ms.
    - Memory Limit: 524288kB.
"""

def merge(lista, listb):
    mergedList = []
    i, j = 0, 0
    while i < len(lista) and j < len(listb):
        if lista[i] < listb[j]:
            mergedList.append(lista[i])
            i += 1
        else:
            mergedList.append(listb[j])
            j += 1
    mergedList.extend(lista[i:])
    mergedList.extend(listb[j:])
    return mergedList
def sort(inputList):
    if len(inputList) <= 1:
        return inputList
    mid = len(inputList)//2
    lista=sort(inputList[:mid])
    listb = sort(inputList[mid:])
    return merge(lista, listb)
n = int(input())
inputList = list(map(int, input().split()))
mergedList=sort(inputList)
print(*mergedList)