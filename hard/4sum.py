from typing import List


def sum4(arr: List[int], target):
    arr.sort()
    n = len(arr)
    sums = []

    ## n-3 because j, left and right will go further than i
    for i in range(n - 3):
        if i > 0 and arr[i] == arr[i - 1]:
            continue

        ## n - 2 because left and right will go further than j
        for j in range(i + 1, n - 2):
            if j > 0 and arr[j] == arr[j - 1]:
                continue

            left = j + 1
            right = n - 1

            while left < right:
                total = sum([arr[i], arr[j], arr[left], arr[right]])

                if total == target:
                    sums.append([arr[i], arr[j], arr[left], arr[right]])

                    while left < right and arr[left] == arr[left + 1]:
                        left += 1

                    while left < right and arr[right] == arr[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1

                elif total < target:
                    left += 1

                else:
                    right -= 1

    return sums



print(sum4([1,0,-1,0,-2,2], 0))

