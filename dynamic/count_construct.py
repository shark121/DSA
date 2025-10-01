
def count(s, arr, memo={}):

    if s in memo:
        return memo[s]

    if s == "":
        return 1
    c = 0

    for el in arr:
        idx = s.find(el)
        if idx == 0:
            res = count(s[len(el)::], arr)
            c += res

    memo[s] = c
    return c

print(count("abcdef", ["ab", "abc", "cd", "def", "abcd"]))
print(count("ab", ["a", "b", "ab"]))
print(count("purple",["purp", "p", "ur", "le", "purpl"]))
print(count("eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeef", ["e", "ee", "eee", "eeeeee"]))