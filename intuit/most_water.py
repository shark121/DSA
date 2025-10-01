


def most_water(arr):
    i = 0
    m = 0

    while i < len(arr) - 1:
        j = i + 1

        while j < len(arr):
            res = min(arr[i], arr[j]) * (j - i)
            m = max(m, res)
            j += 1
        i += 1

    return m




print(most_water([1,8,6,2,5,4,8,3,7]))
