from typing import List


def longest_consecutive(nums: List[int]):
    nums.sort()
    checked = [nums[0]]
    count = 1
    maxi = 1

    for el in nums[1::]:
        if el == checked[-1] + 1:
            count += 1
        else:
            maxi = max(count, maxi)
            count = 1
        checked.append(el)
    maxi = max(count, maxi)

    print(maxi)


# longest_consecutive([0,3,7,2,5,8,4,6,0,1])
longest_consecutive([100,4,200,1,3,2])