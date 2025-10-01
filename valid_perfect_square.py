
def isPerfectSquare(num: int) -> bool:
    if num == 1:
        return True

    var = num // 2

    while var ** 2 > num:
        var //= 2

    while var ** 2 <= num:
        if var ** 2 == num:
            return True
        var += 1

    return False

print(isPerfectSquare(1130000032454))