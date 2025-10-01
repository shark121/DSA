from typing import List


def check_rows(board: List[List[str]]):
    for row in board:
        if row.count("9") > 1:
            return False
    return True


def check_cols(board: List[List[str]]):
    for x in range(len(board)):
        count = 0
        for y in range(len(board[0])):
            if board[y][x] == "9":
                count += 1
                if count > 1:
                    return False

            print(board[y][x])

    return True

def pick_threes(board):
    threes = []
    count = 0
    for x in range(0, len(board), 3):
        n = []
        for y in range(len(board[0])):
            print(y)
            n.append(board[y][count:3 + count])
        count += 3
        threes.append(n)

    for el in threes:
        count = 0
        box = []
        for e1 in el:
            box.append(e1[count:3+count])
            print(e1[count:3+count])
        count += 3
        print(box)





def valid_sudoku(board: List[list[str]]):
    print(check_cols(board))
    pick_threes(board)
    return


valid_sudoku([["5", "3", ".", ".", "7", ".", ".", ".", "."]
                 , ["6", ".", ".", "1", "9", "5", ".", ".", "."]
                 , [".", "9", "8", ".", ".", ".", ".", "6", "."]
                 , ["8", ".", ".", ".", "6", ".", ".", ".", "3"]
                 , ["4", ".", ".", "8", ".", "3", ".", ".", "1"]
                 , ["7", ".", ".", ".", "2", ".", ".", ".", "6"]
                 , [".", "6", ".", ".", ".", ".", "2", "8", "."]
                 , [".", ".", ".", "4", "1", "9", ".", ".", "5"]
                 , [".", ".", ".", ".", "8", ".", ".", "7", "9"]])
