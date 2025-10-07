


def decode_str(s:str):
    string =  ""
    g = ""
    stack = []
    num_stack = []
    num = 0

    for i in range(len(s)):

        if s[i].isdigit():
            num = num*10 + int(s[i])
        elif s[i] == "]":
            prev_string = stack.pop()
            curr_num = num_stack.pop()
            string = prev_string + string * curr_num

        elif s[i] == "[":
            stack.append(string)
            num_stack.append(num)
            num = 0
            string = ""
        else:
            string += s[i]

        print(stack, num_stack)
    return string


print(decode_str("3[a2[c]]"))
print(decode_str("2[c]"))