

def find_ranges(nums):
    if len(nums) == 0:
        return []

    nums.sort()
    ranges = []
    curr = []
    i = 0
    while i < len(nums):
        if curr == [] or nums[i] == curr[-1] + 1:
            curr.append(nums[i])
        else:
            ranges.append(curr)
            curr = [nums[i]]
        i+=1
    ranges.append(curr)

    rstrs = []
    for el in ranges:
        if len(el) > 1:
            rstr = f"{el[0]}->{el[-1]}"
        else:
            rstr = str(el[0])
        rstrs.append(rstr)

    return  rstrs




print(find_ranges([]))
