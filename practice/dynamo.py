


def fib(n):
    if n <= 2:
        return 1

    return fib(n-1) + fib(n-2)

def fib_t(n):
    t = [1] * 2
    c = 2

    while c < n:
        acc = t[c-1] + t[c-2]
        t.append(acc)
        c += 1

    return t[-1]



def can_sum(arr, target):
    if target == 0:
        return [[]]

    if target < 0:
        return None

    x = []
    for el in arr:
        res = target - el
        ans = can_sum(arr, res)

        if ans is not None:
            for y in ans:
                y.append(el)
            x += ans

    return x


def can_sum_t(arr, t):
    res = [False] * (t + 1)
    res[0] = True
    i = 0
    while i <= t:
        if res[i]:
            for el in arr:
                if (i + el) <= t:
                    res[i + el] = True
        i+=1
    print(res)
    return res[t]


print(can_sum([4,3,5,6], 12))
print(can_sum_t([4,3,5,6], 12))

print(fib(4))
print(fib_t(4))



def meeting(ms):
    ms.sort(key=lambda x : x[0])
    print(ms)
    c = 1

    for i in range(1, len(ms)):
        if ms[i][0] < ms[i -1][1]:
            c += 1
    return c

print(meeting([[0,30],[5,10],[15,20]]))
print(meeting([[0,10],[2,5],[6,15]]))
print(meeting([[0,5],[6,10],[4,8]]))