def can(arr, target):
    if target == 0:
        return [[]]

    if target < 0:
        return None

    x = []

    for el in arr:
        rem = target - el
        res = can(arr, rem)

        if res is not None:
            for e in res:
                e.append(el)
            x += res

    return x


print(can([4, 3, 5, 2, 1], 7))


def shortest(target, arr):
    if target == 0:
        return []

    if target < 0:
        return None

    l = None

    for el in arr:
        rem = target - el
        res = shortest(rem, arr)

        if res is not None:
            res.append(el)
            if l is None:
                l = res
            else:
                l = l if len(l) < len(res) else res

    return l


print(shortest(7, [4,3,1,2,5]))