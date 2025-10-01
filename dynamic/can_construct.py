
def non(s, words):
    m = -1
    for w in words:
        m = max(s.find(w), m)
    return m == -1

def construct(s:str, words):
    if s == "":
        return True

    if non(s, words):
        return False

    for el in words:
        idx = s.find(el)
        if idx != -1:
            nw = s[:idx] + s[idx + len(el):]
            print(nw, el, idx)
            if construct(nw, words):
                return True
    return False

# print(construct("abcdef", ["ab", "abc", "cd", "def", "abcd"]))
print(construct("skateboard", ["bo", "rd", "ate", "t", "ska", 'sk', "boar"]))