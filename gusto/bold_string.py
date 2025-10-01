#
#
# def bold(s, words):
#     n = len(s)
#     b = [False] * len(s)
#
#     for i in range(len(words)):
#         wl = len(words[i])
#         occ = s.find(words[i], 0)
#
#         while occ != -1:
#             b[occ: wl + occ] = [True] * wl
#             wl += 1
#             occ = s.find(words[i], wl)
#
#     i = 0
#     res = []
#     while i < n:
#         if not b[i]:
#             res.append(s[i])
#             i += 1
#         else:
#             res.append('<b>')
#             while b[i] and i < n:
#                 res.append(s[i])
#                 i += 1
#             res.append('</b>')
#
#     return "".join(res)
#
# print(bold(s = "abcxyz123" , words = ["abc", "123"]))


# def bold(s, words):
#     n = len(s)
#     b = [False] * n
#
#     for w in words:
#         wl = len(w)
#         occ = s.find(w)
#
#         while occ != -1:
#             b[occ: occ + wl] = [True] * wl
#             wl += 1
#             occ = s.find(w, wl)
#
#     # return b
#     i = 0
#     r = []
#     while i < n:
#         if not b[i]:
#             r.append(s[i])
#             i += 1
#         else:
#             r.append('<b>')
#             while b[i] and i < n:
#                 r.append(s[i])
#                 i += 1
#             r.append('</b>')
#
#     return "".join(r)

# print(bold(s = "abcxyz123" , words = ["abc", "123"]))

#
# def bold(s, words):
#     n = len(s)
#     b = [False] * n
#
#     for w in words:
#         wl = len(w)
#         occ = s.find(w)
#
#         while occ != -1:
#             b[occ:occ+wl] = [True] * wl
#             wl += 1
#             occ = s.find(w, wl)
#
#     r = []
#     i = 0
#
#     while i < n:
#         if not b[i]:
#             r.append(s[i])
#             i += 1
#         else:
#             r.append('<b>')
#             while b[i] and i < n:
#                 r.append(s[i])
#                 i += 1
#             r.append('</b>')
#
#     return "".join(r)



# def bold(s, words):
#     n = len(s)
#     b = [False] * n
#
#     for w in words:
#         wl = len(w)
#         occ = s.find(w)
#
#         while occ != -1:
#             b[occ:occ + wl] = [True] * wl
#             wl += 1
#             occ = s.find(w, wl)
#
#     i = 0
#     r = []
#
#     while i < n:
#         if not b[i]:
#             r.append(s[i])
#             i += 1
#         else:
#             r.append('<b>')
#             while b[i] and i < n:
#                 r.append(s[i])
#                 i += 1
#             r.append('</b>')
#
#     return "".join(r)
#
#
# print(bold(s="abcxyz123", words=["abc", "123"]))


def bold(s, words):
    n = len(s)
    b = [False] * n

    for w in words:
        wl = len(w)
        occ = s.find(w)

        while occ != -1:
            b[occ:occ + wl] = [True] * wl
            wl += 1
            occ = s.find(w, wl)

    i = 0
    r = []

    while i < n:
        if not b[i]:
            r.append(s[i])
            i += 1
        else:
            r.append('<b>')
            while b[i] and i < n:
                r.append(s[i])
                i += 1
            r.append('</b>')

    return "".join(r)


print(bold(s="abcxyz123", words=["abc", "123"]))
