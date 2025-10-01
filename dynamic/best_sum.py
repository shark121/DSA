

def best(target, arr):
    if target == 0:
        return []

    if target < 0:
        return None

    optimal = None
    for el in arr:
        rem = target - el
        res = best(rem, arr)

        if res is not None:
            res += [el]
            if optimal is None:
                optimal = res
            else:
                if len(res) < len(optimal):
                    optimal = res

    return optimal

print(best(7, [8, 2,  1]))