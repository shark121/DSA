from typing import List
import math


def findClosestNumber(nums: List[int]) -> int:
    smallest = math.inf
    for number in nums:
        if abs(number) < smallest:
            smallest = number
        if abs(number) == abs(smallest) and number > smallest:
            smallest = number
    return smallest


print(findClosestNumber([-1,-2,3,4,-5,-10]))
