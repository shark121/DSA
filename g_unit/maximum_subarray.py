

def max_sub(arr):
    maxi = s = arr[0]

    for el in arr:
        s = max(s, s + el)
        maxi = max(s, maxi)

    return maxi




print(max_sub([5,4,-1,7,8]))