from typing import List


def sum4(arr, target):
    arr.sort()
    n = len(arr)
    i = 0
    sums = []
    while i < n - 3:
        if i > 0 and arr[i] == arr[i - 1]:
            continue

        for j in range(n-2):
            if j > i and arr[j] == arr[j-1]:
                continue

            left = j + 1
            right = n - 1

            total = arr[i] + arr[j] + arr[left] + arr[right]

            if total == target:
                sums.append([arr[i], arr[j], arr[left], arr[right]])

                while left < right and arr[left] == arr[left + 1]:
                    left += 1

                while right > left and arr[right] == arr[right - 1]:
                    right -= 1

                right -= 1
                left += 1
            elif total < target:
                left += 1

            else:
                right -= 1

        i += 1

    return sums






print(sum4([1,2,-1,4,5,0, 3], 10))