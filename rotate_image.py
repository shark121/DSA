from typing import List

def rotate_image(matrix: List[List[int]]):
    for x in range(len(matrix)):
        ar = []
        for y in range(len(matrix[0]) -1, -1, -1):
            print(matrix[y][x])
            # ar[y][x] = matrix[y][x]




rotate_image([[1,2,3],[4,5,6],[7,8,9]])