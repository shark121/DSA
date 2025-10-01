
def longest(arr):
    arr.sort()
    l = 0
    curr = 1
    for i in range(1, len(arr)):
        if arr[i] == arr[i -1]:
            continue
        if arr[i] == arr[i - 1] + 1:
             curr += 1
        else:
            l = max(l, curr)
            curr = 1

    return max(curr, l)


print(longest([100,4,200,1,3,2]))
