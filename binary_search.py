


def binary_search(arr, target):
    arr.sort()
    left = 0
    right = len(arr) - 1

    while left < right:
        med = (right - left) // 2

        if arr[left] == target:
            return left
        if arr[right] == target:
            return right

        if target == arr[med + left]:
            return left + med
        if target < arr[med + left]:
            left += med
        if target > arr[med + left]:
            right -= med


print(binary_search([1,2,3,4,4,5,1,0,0,0,0,],5))