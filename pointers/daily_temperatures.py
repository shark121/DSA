from typing import List




def dt(temperatures:List[int]):

    i = 0
    wait = [0] * len(temperatures)
    count = 0

    while i < len(temperatures):
        for el in temperatures[i::]:
            if el < temperatures[i]:
                count += 1
            else:
                wait[i] = count
        i += 1
        count = 0

    return wait

print(dt([73,74,75,71,69,72,76,73]))