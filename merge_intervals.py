from typing import List


def merge_intervals(intervals: List[List[int]]):
    res = [intervals[0]]

    for i in range(1, len(intervals)):
        if res[-1][1] > intervals[i][0]:
            res[-1] = [min(*intervals[i], *res[-1]), max(*intervals[i], *res[-1])]
        else:
            res.append(intervals[i])

    return res


print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
