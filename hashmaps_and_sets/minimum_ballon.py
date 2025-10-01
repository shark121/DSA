import math
from collections import  Counter

def ballons(text):
    b_dict = {
        "a": 1,
        "b": 1,
        "o": 2,
        "l": 2,
        "n": 1
    }

    counts = dict(Counter(text))
    print(counts)
    mini = math.inf
    for k, v in b_dict.items():
        times = math.floor(counts.get(k, 0) / v)
        # print(times)
        if times < mini:
            mini = times

    return mini


print(ballons("leetcode"))
