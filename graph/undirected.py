from typing import List


def build(l: List[List[str]]):
    g = {}

    for el in l:
        x, y = el
        g[x] = g.get(x, []) + [y]
        g[y] = g.get(y, []) + [x]

    return g


a_list = [["i", "j"], ["k", "i"], ["m", "k"], ["k", "l"], ["o", "n"]]


def undirected(l, s, d, g=None,stack=None):
    if stack is None:
        stack = [s]

    explored = set()

    if g is None:
        g = build(l)

    while len(stack) > 0:
        curr = stack.pop()
        if curr == d:
            return True
        explored.add(curr)

        for el in g[curr]:
            if el not in explored:
                stack += el

    return False


print(undirected(a_list, "j", "i"))



def connected(g, s, count=1, visited=set()):
    stack = [s]

    while len(stack) > 0:
        curr = stack.pop()
        for el in g[curr]:
            if el not in visited:
                visited.add(el)
                stack.append(el)

    for k in g:
        if k not in visited:
            count += 1
            return connected(g, k, count=count, visited=visited)

    return count


graph = {
    0 : [8, 1, 5],
    1 : [0],
    5 : [0, 8],
    8 : [0, 5],
    2 : [3, 4],
    3 : [2, 4],
    4 : [3, 2]
}


print(connected(graph, 0))