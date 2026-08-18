def print_number(n):
    if n == 0:
        return
    print_number(n-1)

    print(n, end=" ")

nums = [10,20,30,40,50]

def print_arr(nums, index):
    if index > len(nums) - 1:
        return

    print(nums[index])
    print_arr(nums, index+1)

# print_number(5)

print_arr(nums, 0)
