from collections import Counter

def v_a(a,b):
    a_dict, b_dict = dict(Counter(a)), dict(Counter(b))

    for k, v in a_dict.items():
        if v != b_dict.get(k, 0):
            return False

    return  True


print(v_a("anagram", "nagara"))
