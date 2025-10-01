

def can_sum(target, arr, memo={}):
    if target in memo:
        return memo[target]

    if target == 0:
        return True

    if target < 0:
        return False

    for el in arr:
        res = can_sum(target - el, arr, memo)
        if res:
            return True

        memo[target] = res

    return False

print(can_sum(3001, [2]))
