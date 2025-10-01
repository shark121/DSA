from typing import List


def rotate(matrix:List[List[int]]):
    cpy = matrix.copy()
    ls = []
    for x in range(len(cpy[0])):
        l1 = []
        for y in range(len(cpy[0])):
           l1.append(cpy[y][x])
        ls.append(l1[::-1])

    for i in range(len(ls)):
        matrix[i] = ls[i]

mat = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
rotate(mat)
print(mat)


