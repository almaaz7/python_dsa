def reverse_array(nums, left, right):
    if left >= right:
        return

    nums[left], nums[right] = nums[right], nums[left]

    return reverse_array(nums, left + 1, right - 1)

nums = [1,2,3,4,5,6]
reverse_array(nums, 0, len(nums)-1)
print(nums)