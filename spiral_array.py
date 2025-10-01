from typing import List


def spiral(matrix: List[List[int]]):
    i = 0
    j = 0
    i_d = 1  ## down
    c_d = 1  ## right

    while i < len(matrix):
        while j < len(matrix[0]):
            print(matrix[i][j])
            j += 1
        i += 1
        j = 0


spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
