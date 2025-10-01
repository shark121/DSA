# from typing import List
#
# def longestOnes(nums: List[int], k: int) -> int:
#     maxi = 0
#     curr = 0
#     temp = k
#     i = 0
#     j = 0
#
#     while j < len(nums):
#         if nums[j] != 1 and k > 0:
#             k -= 1
#             curr += 1
#         elif nums[j] != 1:
#             i += 1
#             maxi = max(maxi, curr)
#             k += 1
#             curr = j - i + 1
#         elif nums[j] == 1:
#             curr += 1
#         j += 1
#
#     return maxi
#
#
# print(longestOnes([1,1,1,0,0,0,1,1,1,1,0], k=2))
#

from typing import List


def longestOnes(nums: List[int], k: int) -> int:
    i = 0
    for j in range(len(nums)):
        if nums[j] == 0:
            k -= 1

        if k < 0:
            if nums[i] == 0:
                k += 1
            i += 1

    return j - i + 1

