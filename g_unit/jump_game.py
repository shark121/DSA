

def jump_game(arr):
    goal = len(arr)
    for i in range(len(arr) -1, -1, -1):
        if i + arr[i] >= goal:
            goal = i

    return goal == 0



print(jump_game([3,2,1,0,1]))