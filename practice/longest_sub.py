
def longest(string):
    s = set()
    i = 0
    j = 0
    l = 0

    while j < len(string):
        while string[j] in s:
            s.remove(string[i])
            i += 1
        s.add(string[j])
        l = max(l, len(s))
        j += 1

    return l


print(longest("abcabcbb"))
