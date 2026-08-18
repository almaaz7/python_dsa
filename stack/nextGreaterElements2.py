def nextGreaterElements(nums):
    n = len(nums)
    stack = []
    nge = [0] * n

    for i in range(2*n-1, -1, -1):
        current_index = i % n
        while stack and nums[current_index] >= stack[-1]:
            stack.pop()

        if i < n:
            nge[i] = -1 if not stack else stack[-1]

        stack.append(nums[current_index])

    return nge

nums = [5,4,3,2,1]

print(nextGreaterElements(nums))