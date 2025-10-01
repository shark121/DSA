from typing import List


def longest_prefix(strs):
    if len(strs) == 1:
        return strs[0]

    shrt = min(strs, key=len)
    i = 1
    while i <= len(shrt):
        prefix = shrt[:i]
        for el in strs:
            if el[:i] != prefix:
                return shrt[:i - 1]
        i += 1

    return shrt


print(longest_prefix(["ab", "abc"]))

