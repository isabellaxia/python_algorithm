"""
Problem: 12. Merge ordered arrays

Description:
    Merge two descending-order sorted arrays into a single descending-order 
    array. You are forbidden from using built-in sorting functions or 
    writing your own sorting algorithm.

Input Detail:
    The value -1 marks the end of each input line and is not part of 
    the data.

Constraint:
    Up to 100,000 integers per list.
"""

def merge(lista, listb):
    mergedList = []
    i, j = 0, 0
    while i < len(lista) and j < len(listb):
        if lista[i] > listb[j]:
            mergedList.append(lista[i])
            i += 1
        else:
            mergedList.append(listb[j])
            j += 1
    mergedList.extend(lista[i:])
    mergedList.extend(listb[j:])
    return mergedList
def sort(mergedList):
    if len(mergedList) <= 1:
        return mergedList
    mid = len(mergedList)//2
    lista=sort(mergedList[:mid])
    listb = sort(mergedList[mid:])
    return merge(lista, listb)
lista = list(map(int, input().split()))
listb = list(map(int, input().split()))
mergedList=merge(lista, listb)
hi = mergedList[0:-2]
print(*hi)