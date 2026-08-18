def array_sum(nums, n):
    if n == 1:
        return nums[0]

    return nums[n-1] + array_sum(nums, n-1)

nums = [1,2,3,4,5]
print(array_sum(nums, len(nums)))