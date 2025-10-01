
def has(g, s, d):
    q = [s]

    while len(q) > 0:
        cur = q.pop(0)
        # print(cur)
        if cur == d:
            return True
        for el in g[cur]:
            q.append(el)
    return False


def has_r(g, s, d, stack=None):


    return False

graph = {
    "f" : ["g", "i"],
    "g" : ["h"],
    "h" : [],
    "i" : ["g", "k"],
    "j" : ["i"],
    "k" : []
}

# print(has(graph, "f", "k"))
print(has_r(graph, "f", "k"))
