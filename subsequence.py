def subsequence(s, t):
    l = len(s)
    i = 0
    j = 0
    while i < l and j < len(t):
        if s[i] == t[j]:
            i += 1
        j += 1

    return i == l

print(subsequence("abcde", "lsdanjklnbcd"))
