def largest(g, s, m=0, visited=set()):
    c = 0
    stack = [s]

    while len(stack) > 0:
        curr = stack.pop()
        visited.add(curr)
        for el in g[curr]:
            if el not in visited:
                stack.append(el)
                c += 1

    m = max(m, c)

    for k in g:
        if k not in visited:
            m = max(largest(g, k, m=m, visited=visited), m)

    return m


graph = {
    0 : [8, 1, 5],
    1 : [0],
    5 : [0, 8],
    8 : [0, 5],
    2 : [3, 4],
    3 : [2, 4],
    4 : [3, 2]
}
print(largest(graph, 0))

