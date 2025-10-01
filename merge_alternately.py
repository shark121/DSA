
def mergeAlternately(word1, word2):
    shrt = min(len(word1), len(word2))
    alt = ""
    for i in range(shrt):
        alt += word1[i]
        alt += word2[i]

    alt += word1[shrt:] + word2[shrt:]

    return alt


print(mergeAlternately("abc", "efgiop"))
