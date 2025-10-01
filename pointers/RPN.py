from typing import List


def add(a, b):
    return a + b


def divide(a, b):
    return int(a / b)


def multiply(a, b):
    return a * b


def subtract(a, b):
    return a - b


def rpn(arr: List[str]):
    stack = []
    operations_mapping = {
        "+": add,
        "/": divide,
        "-": subtract,
        "*": multiply
    }

    for el in arr:
        if el in operations_mapping.keys():
            b = stack.pop()
            a = stack.pop()
            ans = operations_mapping[el](a, b)
            stack.append(ans)
        else:
            stack.append(int(el))

    return stack[0]


print(rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]))

# print(rpn(["4","13","5","/","+"]))