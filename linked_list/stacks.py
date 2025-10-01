def baseball(arr):
    stack = []

    for el in arr:
        if el == 'C':
            stack.pop()
        elif el == 'D':
            stack.append(stack[-1] * 2)
        elif el == '+':
            stack.append(stack[-1] + stack[-2])
        else:
            stack.append(int(el))

    return sum(stack)


# print(baseball(["5", "-2", "4", "C", "D", "9", "+", "+"]))
# print((baseball(["1", "C"])))


def valid_parentheses(s):
    stack = []

    m = {
        ")": "(",
        "}": "{",
        "]": "["
    }

    for el in s:
        if el in m and stack[-1] == m[el]:
            stack.pop()
        else:
            stack.append(el)

    print(stack)
    return len(stack) == 0


# print(valid_parentheses("()[]{}"))
# print(valid_parentheses("([)]"))
# print(valid_parentheses('([])'))


def RPN(tokens):
    stack = []

    def add(a, b):
        return a + b

    def div(a, b):
        return int(a / b)

    def mul(a, b):
        return a * b

    def sub(a, b):
        return a - b

    for el in tokens:
        if el == "/":
            a = stack.pop()
            b = stack.pop()
            stack.append(div(b, a))

        elif el == "*":
            a = stack.pop()
            b = stack.pop()
            stack.append(mul(a, b))

        elif el == "+":
            a = stack.pop()
            b = stack.pop()
            stack.append(add(a, b))

        elif el == "-":
            a = stack.pop()
            b = stack.pop()
            stack.append(sub(b, a))
        else:
            stack.append(int(el))

    return stack[0]


# print(RPN(["4","13","5","/","+"]))
# print(RPN(["2","1","+","3","*"]))
# print(RPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))



def daily_temps(temps):
    stack = []

    for i in range(len(temps)):
        c = 1
        for x in range(i+1, len(temps)):
            if temps[x] < temps[i]:
                c += 1
            else:
                stack.append(c)
                break
            if x == len(temps) - 1:
                stack.append(0)

    return stack + [0]

print(daily_temps([73,74,75,71,69,72,76,73]))
print(daily_temps([30,40,50,60]))