import heapq


def kth(arr, k):
    for i in range(len(arr)):
        arr[i] = -arr[i]

    heapq.heapify(arr)

    for _ in range(k - 1):
        heapq.heappop(arr)

    return -heapq.heappop(arr)


print(kth([5, 6, 7, 1, 2, 3], 1))
