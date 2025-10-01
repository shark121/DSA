from typing import List
from collections import Counter


def wordBreak(s: str, wordDict: List[str]) -> bool:
    s = Counter(s)
    ws = set()
    for el in wordDict:
        c = Counter(el)
        for k, v in c.items():
            if k not in s.keys() or v > s[k]:
                return False
            # s[k] -= v
    return True


print(wordBreak("leetcode", ["leet", "code"]))
