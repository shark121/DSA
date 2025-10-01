

def max_Avg(arr, k):
    i = 0
    j = k
    m = s = sum(arr[:j])

    while j < len(arr):
        s = s - arr[i] + arr[j]
        m = max(m, s)
        j += 1
        i += 1

    return m / k


print(max_Avg([1,12,-5,-6,50,3], 4))