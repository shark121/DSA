# def perm(arr):
#     if not arr:
#         return [[]]
#
#     x = []
#
#     for i in range(len(arr)):
#         n = arr[:i] + arr[i+1:]
#         for a in perm(n):
#             # print(a)
#             a.append(arr[i])
#             x.append(a)
#         # for y in x:
#         #     return
#         # n.append(arr[i])
#
#
#     print(x)
#     return x
#
#
#
# print(perm([1,2,3]))



def perm(arr):
    if not arr:
        return [[]]
    x = []
    for i in range(len(arr)):
        n = arr[:i] + arr[i+1:]
        for el in perm(n):
            x.append([arr[i]] + el)

    return x

print(perm([1,2,3,4]))