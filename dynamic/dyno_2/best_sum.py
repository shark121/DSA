#
#
# def best(target, arr):
#     if target == 0:
#         return []
#
#     if target < 0:
#         return None
#
#     optimal = None
#
#     for el in arr:
#         rem = target - el
#         res = best(rem, arr)
#         if res is not None:
#             res += [el]
#
#             if optimal is None:
#                 optimal = res
#             else:
#                 optimal = res if len(res) < len(optimal) else optimal
#
#     return optimal
#
#
# print(best(7, [4, 3, 5, 1]))


def all_can(target, arr):
    if target == 0:
        return [[]]

    if target < 0:
        return None

    x = []
    for el in arr:
        rem = target - el
        res = all_can(rem, arr)

        if res is not None:
            for b in res:
                b.append(el)
            x += res

    return x

# print(all_can(7, [4, 3, 5, 2]))

def none(s, arr):
    m = 0

    for el in s:
        m = min(m, s.find(el))

    return  m != 0

def construct(target:str, arr):

    if target == "":
        return [[]]

    # if none(target, arr):
    #     return None

    x = []
    for el in arr:
        if target.find(el) == 0:
            rem = target[len(el)::]
            res = construct(rem, arr)
            if res is not None:
                for r in res:
                    r.append(el)
                x += res

    return x

print(construct("abc", ["a", "b", "c", "abc", "ab", "c"]))



def grid_traveller(m, n):
    if m == 0 or n == 0:
        return 0
    if m == 1 and n == 1:
        return 1

    return grid_traveller(m -1, n) + grid_traveller(m, n-1)

print(grid_traveller(3, 3))