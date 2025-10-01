

def valid(pars):
    stack = []
    mapping = {
        ")" : "(",
        "}" : "{",
        "]" : "["
    }

    for el in pars:
        if el in mapping and stack[-1] == mapping[el]:
            stack.pop(-1)
        else:
            stack.append(el)

    return len(stack) == 0



print(valid("([])"))