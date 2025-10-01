


def most_water(arr):
    i = 0
    n = len(arr)
    j = n - 1
    maxi = 0

    while i < n:
        for x in range(i, n):
            prod = min(arr[i] , arr[x]) * (x - i)
            maxi = max(prod, maxi)
        i+= 1



    return maxi


print(most_water([1,8,6,2,5,4,8,3,7]))