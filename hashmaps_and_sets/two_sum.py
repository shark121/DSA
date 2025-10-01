#
# def two_sum(arr, target, nt=[]):
#     if nt is None:
#         nt = []
#
#     if not arr:
#         return  [],[]
#
#     targets = []
#     non_targets = []
#     for i in range(len(arr)):
#         n = arr[:i] + arr[i+1:]
#
#         for t, nt in two_sum(n, target):
#             if sum(nt) + arr[i] == target:
#                 targets += [*nt, arr[i]]
#             else:
#                 non_targets = [*nt, *non_targets]
#             targets.append(t)
#
#     return targets, non_targets
#
#
# two_sum([1,2], 4)


def two_sum(arr, target):
    sums = []

    for i, num in enumerate(arr):
        opp = target - num
        new_arr = arr[:]
        new_arr.pop(i)
        if opp in new_arr:
            sums.append([i, arr.index(opp)])
            arr.pop(arr.index(opp))


        print(i, num)
    return  sums
print(two_sum([1,2,3,4, 5], 9))