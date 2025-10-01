


def perm(arr, target=None):
    if not arr:
        return [[]]

    x = []
    for i in range(len(arr)):
        ar = arr[:i] + arr[i+1:]
        for a in perm(ar):
            x.append(a + [arr[i]])

    return x




print(perm([2, 3, 1, 4]))