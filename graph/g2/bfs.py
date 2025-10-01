


def dfs(g, s):
    stack = [s]

    while len(stack) > 0:
        curr = stack.pop()
        print(curr, end="")
        for el in g[curr]:
            stack.append(el)



def dfs_recursive(g, s):

    print(s, end="")
    for el in g[s]:
        dfs_recursive(g, el)
    return

g = {
    "a" : ["c", "b"],
    "b" : ["d"],
    "c" : ["e"],
    "d" : ["f"],
    "e" : [],
    "f" : []
}

dfs(g, "a")




print("\n")

dfs_recursive(g, "a")