def valid(string):
    letters = list("abcedefghijklmnopqrstuvwxyz")
    formatted = ""

    for l in list(string.lower()):
        if l in letters:
            formatted += l

    i = 0
    j = len(formatted)
    while i < len(formatted):
        if formatted[i] != formatted[j - 1]:
            return False
        if j == i :
            return True
        i += 1
        j -= 1

    return True


# print(valid("A man, a plan, a canal: Panama"))
print(valid("da"))