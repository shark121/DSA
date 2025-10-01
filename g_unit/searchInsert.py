from typing import List

def searchInsert( nums: List[int], target: int) -> int:
    left = 0
    right = len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        n = nums[mid]

        if n == target:
            return mid

        if n < target:
            left = mid

        if n > target:
            right = mid

    if nums[left] == target:
        return left

    return right


print(searchInsert([1,3,5,6], 5))


print([])


