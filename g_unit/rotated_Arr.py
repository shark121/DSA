from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        step = 1
        if nums[-1] < target:
            step = -1

        if step < 0:
            for i in range(len(nums) - 1, -1, step):
                print(i)
                if nums[i] == target:
                    return i
        else:
            for i in range(len(nums)):
                print(i)
                if nums[i] == target:
                    return i

        return -1
