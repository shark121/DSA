# def int_to_eng(num):
#     lt20 = [
#         "", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", 'ten', "eleven",
#         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen",
#     ]
#     tens = ['', 'ten', 'twenty', 'thirty', 'forty', "fifty", "sixty", "seventy", "eighty", "ninety" ]
#     hs = ["", "thousand", "million", "billion"]
#
#     def helper(n):
#         if n == 0:
#             return " "
#         elif n < 20:
#             return lt20[n] + " "
#         elif n < 100:
#             return tens[n // 10] + " " + helper(n % 10)
#         else:
#             return lt20[n // 100] + " Hundred " + helper(n % 100)
#
#     i = 0
#     res = ""
#     while num > 0:
#         if num % 1000 != 0:
#             res = helper(num % 1000) + hs[i] + " " + res
#         num //= 1000
#         i += 1
#
#     return res
#
# print(int_to_eng(124450))

#
# def conv(n):
#     lt20 = ["", "one", "two", "three", "four", "five", "six", "seven",
#             "eight", "nine", "ten", "eleven", "twelve", "thirteen",
#             "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen",]
#
#     tens = ["", "ten",  "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
#
#     thousands = ["", "thousand", "million", "billions"]
#
#     def helper(n):
#         if n == 0:
#             return ""
#         elif n < 20:
#             return lt20[n] + " "
#         elif n < 100:
#             return tens[n // 10] + ' ' + helper(n % 10)
#         else:
#             return lt20[ n // 100] + ' Hundred ' + helper( n % 100)
#
#     i = 0
#     r = ""
#
#     while n > 0:
#         if n % 1000 != 0:
#             r = helper( n % 1000) + thousands[i] + r
#         n //= 1000
#         i += 1
#     return r
#
#     # print(len(lt20))
#
# print(conv(1_267))

# print(2121 % 100


def conv(num):
    lt20 = ["", "one", "two", "three", "four", "five", "six", "seven",
                "eight", "nine", "ten", "eleven", "twelve", "thirteen",
                "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen",]

    tens = ["", "ten",  "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

    thousands = ["", "thousand", "million", "billions"]

    def div(n):
        if n == 0:
            return ""
        elif n < 20:
            return lt20[n] + " "
        elif n < 100:
            return tens[n // 10] + " " + div(n % 10)
        else:
            return div(n // 100) + " Hundred " + div(n % 100)

    i = 0
    r = ""

    while num > 0:
        if num % 1000 != 0:
            r = div( num % 1000) + thousands[i] + r
        num //= 1000
        i += 1

    return r

print(conv(2345))




