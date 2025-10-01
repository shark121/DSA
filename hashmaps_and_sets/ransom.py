def ransom(r, m):
    r, m = "".join(sorted(r)), "".join(sorted(m))
    print(r, m)
    return r in m


print(ransom("baa","baab"))
