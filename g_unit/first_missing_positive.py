from typing import List

def firstMissingPositive(nums: List[int]) -> int:
    nums.sort()
    curr = 1
    i = 0

    for el in nums:
        if el == curr:
            curr += 1

    return curr


print(firstMissingPositive([0,1,2,3,4,5]))