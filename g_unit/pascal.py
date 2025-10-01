def pascal(term):
    t = 1
    if term == 1:
        return [1]

    else:
        rows = [[1]]

        while t < term:
            new = [1]
            for i in range(1, len(rows[-1])):
                s = rows[-1][i] + rows[-1][i-1]
                new.append(s)
            new.append(1)
            rows.append(new)
            t += 1

    return rows

print(pascal(5))