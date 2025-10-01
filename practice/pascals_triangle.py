


def pascal(term):
    arr = [[1]]
    for i in range(term):
        curr = arr[-1]
        n = [1]
        for i in range(len(curr) - 1):
            s = curr[i] + curr[i+1]
            n.append(s)
        n.append(1)
        arr.append(n)
    return arr




print(pascal(5))