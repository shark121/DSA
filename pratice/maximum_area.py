def max_area(g):
    m = 0
    navs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    top, bottom = 0, len(g) - 1
    left, right = 0, len(g[0]) - 1

    visited = set()

    def dfs(x, y):
        area = 1
        stack = [(x, y)]

        while len(stack) > 0:
            curr = stack.pop()
            visited.add(curr)
            for a, b in navs:
                a += curr[0]
                b += curr[1]

                if top <= a <= bottom and left <= b <= right:
                    if g[a][b] == 1 and (a, b) not in visited:
                        area += 1
                        stack.append((a, b))

        return area

    for x in range(len(g)):
        for y in range(len(g[0])):
            if g[x][y] == 1:
                m = max(dfs(x, y), m)

    return m


graph = [[0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0]
    , [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]
    , [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0]
    , [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]
    , [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]]

print(max_area(graph))
