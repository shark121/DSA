def roman_numerals(s):
    numeral_map = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }

    total = 0
    for i in range(len(s) - 1):
        if numeral_map[s[i]] > numeral_map[s[i + 1]] or s[i] == s[i + 1]:
            total += numeral_map[s[i]]
        else:
            total -= numeral_map[s[i]]
    total += numeral_map[s[-1]]
    return total


print(roman_numerals("MCMXCIV"))

