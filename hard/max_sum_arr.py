from typing import List

### Kadane’s Algorithm

def max_sum_arr(nums: List[int]):
    max_sum=curr_sum=nums[0]

    for el in nums:
        curr_sum = max(el, curr_sum + el)
        max_sum = max(curr_sum, max_sum)

    return max_sum




print(max_sum_arr([-2,1,-3,4,-1,2,1,-5,4]))