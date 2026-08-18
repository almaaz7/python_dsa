nums = [1,4,6,8,15,20]
target = 15

def binary_search(nums, target):
    left = 0
    right = len(nums)-1
    mid = left + (right - left) // 2

    while left <= right:

        mid = left + (right - left) // 2

        if nums[mid] == target:
            return True

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return False

print(binary_search(nums,22))
        