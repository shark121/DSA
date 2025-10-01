def valid_sq(num):
    if num == 0 or num == 1:
        return True

    x = num // 2

    while x ** 2 > num:
        x /= 2

    while x**2 <= num:
        if x ** 2 == num:
            return True

        x += 1

    return False


# print(valid_sq(81))


def first_bad(n,b):
    vs = [i for i in range(n)]
    return

print(first_bad(5, 4))