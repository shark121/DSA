import math


def max_profit(arr):
    largest = 0
    a, b = 0, 0
    while a < len(arr):
        res = arr[b] - arr[a]
        if res > largest:
            largest = res
        if b == len(arr) - 1:
            b = a + 1
            a = a + 1
        else:
            b += 1
    return largest


def maxDiff(arr):
    if not arr:
        return 0

    minVal = arr[0]
    maxDiff = 0
    for i in range(len(arr)):
        if arr[i] < minVal:
            minVal = arr[i]
        else:
            maxDiff = max(maxDiff, arr[i] - minVal)

    return maxDiff




print(max_profit([7,1,5,3,6,4]))
print(maxDiff([7,1,5,3,6,4]))

