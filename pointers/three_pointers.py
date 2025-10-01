from typing import List

def three_sum(numbers: List[int]):
    numbers.sort()
    n = len(numbers)
    threes = []

    for i in range(n):
        if i > 0 and numbers[i] == numbers[i - 1]:
            continue

        left = i + 1
        right = n - 1

        while left < right:
            s = numbers[left] + numbers[right] + numbers[i]
            if s == 0:
                threes.append([numbers[left], numbers[right], numbers[i]])
                while left < right and numbers[left] == numbers[left+ 1]:
                    left += 1
                while left < right and numbers[right] == numbers[right - 1] :
                    right -= 1

                left += 1
                right -= 1

            elif s < 0:
                left += 1
            else:
                right -= 1






    return threes


print(three_sum([-1,0,1,2,-1,-4]))