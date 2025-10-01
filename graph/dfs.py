
def dfs(graph, source, stack=[],  t=set()):
    stack = []
    t.add(source)
    print(source)
    for el in graph[source]:
        if el not in stack and el not in t:
            stack.append(el)
            dfs(graph, stack.pop(), stack, t)

    return

g = {
    "a" : ["b", "c"],
    "b" : ["d"],
    "c" : ["e"],
    "d" : ["f"],
    "e" : [],
    "f" : []
}

dfs(g, "a")
