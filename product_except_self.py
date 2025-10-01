from typing import List

def product_except_self(nums:List[int]):
    prods = []
    for i in range(len(nums)):
        curr = nums[:i] + nums[i:]



print([x*y for x, y in zip([1,2],[3,4])])