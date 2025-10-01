def characterReplacement(s: str, k: int) -> int:
    left = 0
    right = 0
    nones = 0
    curr = s[0]
    maxi = 0

    while right < len(s):
        if s[right] != curr:
            nones += 1

        while nones > k:
            if s[left] == curr:
                nones -= 1
                curr = s[left]
            left += 1

        maxi = max(maxi, right - left + 1)
        right += 1

    return maxi



print(characterReplacement("ABAB", 2))