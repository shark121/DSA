
def grid(n, m, memo={}):
    if n == 0 or m == 0:
        return 0
    if n == 1 or m == 1:
        return 1
    k = str(n) + str(m)
    if k in memo:
        return memo[k]
    else:
        memo[k] = grid(n -1, m) + grid(n, m - 1)
    return memo[k]


print(grid(18, 18))