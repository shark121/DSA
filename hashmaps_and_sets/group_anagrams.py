from typing import List


def group_anagrams(strs: List[str]):
    mapping = {}

    for el in strs:
        sorted_el = "".join(sorted(el))
        if sorted_el in mapping.keys():
            mapping[sorted_el] += [el]
        else:
            mapping[sorted_el] = [el]

    print([v for v in mapping.values()])


group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
