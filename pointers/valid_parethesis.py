def valid(string: str):
    opposites = {
        "(": ")",
        "{": "}",
        "[": "]"
    }

    stack = []


print(valid("([])"))
