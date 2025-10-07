#
# #collect coords of all the 1 els
# # check if i can reach all of them from one point
# # if not i can just keep searching from a point where i could not reach previously
#
# def number(g, start=None, visited=None):
#     top, bottom = 0, len(g) - 1
#     left, right = 0, len(g[0]) -1
#     count = 1
#
#     if visited is None:
#         visited=set()
#
#     coords = []
#     stack = []
#     for x in range(len(g)):
#         for y in range(len(g[0])):
#             if g[x][y] == "1":
#                 coords.append((x, y))
#
#     if start is None:
#         stack.append(coords[0])
#         visited.add(coords[0])
#     else:
#         stack.append(start)
#
#     while len(stack) > 0:
#         curr = stack.pop()
#         # print(curr, stack, visited)
#         visited.add(curr)
#         ns = [(curr[0] - 1, curr[1]), (curr[0] + 1, curr[1]), (curr[0], curr[1] + 1), (curr[0], curr[1] - 1)]
#         print(curr, ns)
#         for el in ns:
#             if top <= el[0] <= bottom and left <= el[1] <= right:
#                 if el in coords and el not in visited:
#                     stack.append(el)
#
#         print(stack)
#     for el in coords:
#         if el not in visited:
#             count += number(g, el, visited)
#
#     return count
#
#
# islands = [
#   ["1","1","1","1","0"],
#   ["1","1","0","1","0"],
#   ["1","1","0","0","0"],
#   ["0","0","0","0","0"]
# ]
#
# # print(number(islands))
# print(number([
#   ["1","1","0","0","0"],
#   ["1","1","0","0","0"],
#   ["0","0","1","0","0"],
#   ["0","0","0","1","1"]
# ]))
