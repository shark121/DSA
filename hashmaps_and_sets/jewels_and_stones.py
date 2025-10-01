
def jewels(js, stones):
    count = 0

    for x in js:
        count += stones.count(x)

    return count

print(jewels("aA","aAAbbbbb"))