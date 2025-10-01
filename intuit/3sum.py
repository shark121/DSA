def sum(nums):
    i = 0
    nums.sort()
    n = len(nums)
    res = []
    while i < n - 2:
        while i > 0 and nums[i - 1] == nums[i]:
            i += 1
            continue

        j = i + 1
        k = n - 1
        while j < k:

            s = nums[i] + nums[j] + nums[k]

            if s == 0:
                res.append([nums[i], nums[j], nums[k]])

                while j < k and nums[j] == nums[j + 1]:
                    j += 1

                while j < k and nums[k - 1] == nums[k]:
                    k -= 1

                j += 1
                k -= 1

            elif s < 0:
                j += 1

            else:
                k -= 1
        i += 1

    return res


print(sum([-1, 0, 1, 2, -1, -4]))
