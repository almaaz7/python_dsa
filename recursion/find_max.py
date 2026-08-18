def find_max(nums, index):
    if index == 1:
        return nums[0]

    return max(nums[index-1], find_max(nums, index-1))

nums = [4, 7, 2, 9, 1]
print(find_max(nums, len(nums)))