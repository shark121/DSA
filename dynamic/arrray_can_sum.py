
def single(target, arr):
    if target < 0:
        return None

    if target == 0:
        return []

    for el in arr:
        res = single(target - el, arr)
        if res is not None:
            return res + [el]

    return None


def multiple(target, arr):
    if target == 0:
        return [[]]

    if target < 0:
        return None

    x = []
    for el in arr:
        res = multiple(target - el, arr)
        if res is not None:
            for box in res:
                box.append(el)
            x += res

    return x

print(multiple(7, [5, 3, 4, 7]))

