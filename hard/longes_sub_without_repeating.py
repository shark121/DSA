def longest(s):
    i = 0
    j = 0
    longest = 0
    seen = set()

    while i < len(s) and j < len(s):
        while s[j] in seen:
            seen.remove(s[i])
            i += 1
        longest = max(longest, j - i + 1)
        seen.add(s[j])
        j += 1
    return longest


print(longest("pwwkew"))
