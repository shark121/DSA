graph = [[4, 3, 1], [3, 2, 4], [3], [4], []]

def build(g):
    n = len(g)
    new = {}

    for i in range(n):
        new[i] = g[i]

    return new

print(build(graph))


def all_paths(g, s=0, d=4, c=0):
    stack = [s]

    while len(stack) > 0:
        print(stack)
        curr = stack.pop()
        for el in g[curr]:
            if el == d:
                c += 1
            else:
                stack.append(el)
                c += all_paths(g, stack.pop(), 4, c)

    return c

print(all_paths(build(graph)))