from typing import List


def fullJustify(words: List[str], maxWidth: int) -> List[str]:
    count = len(words[0])
    els = []
    i = 0


    while count < 16 and i < len(words):
        els.append(words[i])
        if i < len(words) - 1:
            count += len(words[i + 1])
        else:
            break
        i += 1
    print(count)
    return els


print(fullJustify(["This", "is", "an", "example", "of", "text", "justification."], 16))

print(" d"*3)