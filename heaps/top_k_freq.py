

def top_freq(arr, k):
    counts = {}
    s = set()
    for el in arr:
        counts[el] = counts.get(el, 0) + 1
        s.add(el)

    s_l = list(s)

    s_l.sort(key=lambda x: -counts[x])

    print(counts)

    return s_l[:k]

print(top_freq([1,1,1,2,2,3], 2))